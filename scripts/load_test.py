"""Send a bounded load to one URL and report latency, errors and ECS task changes. Standard library only."""
import argparse
import http.client
import json
import shutil
import ssl
import subprocess
import sys
import threading
import time
from urllib.parse import urlsplit

LOCAL = {"127.0.0.1", "localhost", "::1"}


def percentile(ordered, share):
    return ordered[min(len(ordered) - 1, max(0, -(-len(ordered) * share // 100) - 1))] if ordered else None


def request(target, timeout, context):
    """Return (status or error name, seconds). Certificates are always verified."""
    started = time.perf_counter()
    kind = http.client.HTTPSConnection if target.scheme == "https" else http.client.HTTPConnection
    options = {"context": context} if target.scheme == "https" else {}
    connection = kind(target.hostname, target.port, timeout=timeout, **options)
    try:
        connection.request("GET", (target.path or "/") + (f"?{target.query}" if target.query else ""))
        reply = connection.getresponse()
        reply.read()
        outcome = reply.status
    except (OSError, http.client.HTTPException) as error:
        outcome = type(error).__name__
    finally:
        connection.close()
    return outcome, time.perf_counter() - started


def task_count(cluster, service):
    """Read-only call with the caller's own AWS session."""
    answer = subprocess.run([shutil.which("aws") or "aws", "ecs", "describe-services", "--cluster", cluster,
                             "--services", service, "--output", "json"], capture_output=True, text=True, timeout=30)
    if answer.returncode:
        raise RuntimeError("AWS did not return the service.")
    found = json.loads(answer.stdout)["services"][0]
    return {"desired": found["desiredCount"], "running": found["runningCount"]}


def run(url, workers, seconds, rate=0, timeout=10, watch=None, interval=15):
    target, lock, results, tasks = urlsplit(url), threading.Lock(), [], []
    context = ssl.create_default_context() if target.scheme == "https" else None
    started = time.monotonic()
    deadline, slot = started + seconds, [started]

    def worker():
        while True:
            if rate:
                with lock:
                    begin, slot[0] = slot[0], max(slot[0], time.monotonic()) + 1 / rate
                if begin >= deadline:
                    return
                time.sleep(max(0, begin - time.monotonic()))
            if time.monotonic() >= deadline:
                return
            outcome = request(target, timeout, context)
            with lock:
                results.append(outcome)

    def observer():
        while True:
            try:
                sample = watch()
            except Exception as error:  # A failed reading must not stop the load.
                sample = {"error": str(error)}
            tasks.append({"second": round(time.monotonic() - started), **sample})
            if time.monotonic() + interval >= deadline:
                return
            time.sleep(interval)

    threads = [threading.Thread(target=worker) for _ in range(workers)]
    if watch:
        threads.append(threading.Thread(target=observer))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    elapsed = time.monotonic() - started
    outcomes = {}
    for outcome, _ in results:
        outcomes[str(outcome)] = outcomes.get(str(outcome), 0) + 1
    good = sorted(duration for outcome, duration in results if outcome == 200)
    report = {
        "url": url, "workers": workers, "seconds": round(elapsed, 1), "requests": len(results), "outcomes": outcomes,
        "requests_per_second": round(len(results) / elapsed, 1),
        "error_percent": round(100 * (1 - len(good) / len(results)), 2) if results else 100.0,
        "latency_ms": {f"p{share}": round(percentile(good, share) * 1000, 1) for share in (50, 95, 99)} if good else {},
    }
    return {**report, "tasks": tasks} if watch else report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--workers", type=int, default=10)
    parser.add_argument("--seconds", type=int, default=30)
    parser.add_argument("--rate", type=float, default=0, help="Maximum requests per second. 0 means no limit.")
    parser.add_argument("--confirm-host", help="Required for any host other than this computer.")
    parser.add_argument("--max-p95-ms", type=float)
    parser.add_argument("--max-error-percent", type=float, default=1)
    parser.add_argument("--ecs-cluster")
    parser.add_argument("--ecs-service")
    args = parser.parse_args(argv)
    target = urlsplit(args.url)
    if target.scheme not in ("http", "https") or not target.hostname:
        parser.error("Use a complete http or https URL.")
    if target.hostname not in LOCAL and args.confirm_host != target.hostname:
        parser.error("Test only systems you own. Repeat the exact host with --confirm-host.")
    if not (1 <= args.workers <= 200 and 1 <= args.seconds <= 1800 and args.rate >= 0):
        parser.error("Use 1-200 workers, 1-1800 seconds and a rate of 0 or more.")
    if bool(args.ecs_cluster) != bool(args.ecs_service):
        parser.error("Give both --ecs-cluster and --ecs-service.")
    watch = (lambda: task_count(args.ecs_cluster, args.ecs_service)) if args.ecs_cluster else None
    report = run(args.url, args.workers, args.seconds, args.rate, watch=watch)
    p95 = report["latency_ms"].get("p95")
    passed = report["error_percent"] <= args.max_error_percent and p95 is not None and (
        args.max_p95_ms is None or p95 <= args.max_p95_ms)
    print(json.dumps({**report, "passed": passed}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
