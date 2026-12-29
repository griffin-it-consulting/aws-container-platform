"""Standard-library HTTP application and ECS health contract."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import signal
import time
from threading import Thread
from urllib.parse import parse_qs, urlsplit


def budget(query):
    """CPU milliseconds requested by a load test, between 1 and 200."""
    try:
        return min(200, max(1, int(parse_qs(query).get("ms", ["50"])[0])))
    except ValueError:
        return 50


def burn(milliseconds):
    limit = time.thread_time() + milliseconds / 1000
    while time.thread_time() < limit:
        sum(range(2000))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path, query = urlsplit(self.path).path, urlsplit(self.path).query
        status, value = {
            "/health": (200, {"status": "ok"}), "/ready": (200, {"ready": True}),
            "/": (200, {"service": os.getenv("APP_NAME", "container-platform-reference")}),
        }.get(path, (404, {"error":"not found"}))
        # Closed unless the service sets LOAD_TEST=enabled. It only exists to raise CPU during a test.
        if path == "/work" and os.getenv("LOAD_TEST") == "enabled":
            burn(budget(query))
            status, value = 200, {"cpu_ms": budget(query)}
        data = json.dumps(value).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_request(self, code="-", size="-"):
        print(json.dumps({"http_status":code,"event":"http_request"}),flush=True)


class Server(ThreadingHTTPServer):
    # The default queue of 5 refuses connections when several clients arrive at once.
    request_queue_size = 128


def serve():
    port=int(os.getenv("PORT","8080"))
    with Server(("0.0.0.0", port),Handler) as server:
        def stop(signum, frame):
            Thread(target=server.shutdown,daemon=True).start()
        signal.signal(signal.SIGTERM,stop)
        signal.signal(signal.SIGINT,stop)
        print(json.dumps({"event":"started","port":port}),flush=True)
        server.serve_forever()


if __name__=="__main__":
    serve()
