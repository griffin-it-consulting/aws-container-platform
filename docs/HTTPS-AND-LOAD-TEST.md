# HTTPS, autoscaling and load test

HTTPS and autoscaling are written in Terraform and tested with a simulated provider. The load test has run only against a local server. **None of this has run in AWS yet.** [Versión en español](HTTPS-Y-CARGA.es.md)

## What you need

- A domain and an ACM certificate already issued in the same Region.
- A bucket for load balancer logs.
- Permission from the owner of the AWS account. The load balancer, the tasks and the network cost money while they exist.

## Prepare the configuration

Copy [the example](../examples/https-autoscaling/platform.yaml) to `config/platform.local.yaml` and replace the placeholder values. It sets:

| Setting | Value | Why |
| --- | --- | --- |
| Listener 443 | TLS 1.2 or 1.3 | `ELBSecurityPolicy-TLS13-1-2-2021-06` |
| Listener 80 | 301 redirect | It never serves the application |
| Allowed addresses | Only yours | The test endpoint must not be public |
| Tasks | 2 minimum, 6 maximum | One can fail without stopping the service |
| Target | 60% average CPU | Leaves room while new tasks start |

Then follow the [deployment guide](DEPLOYMENT.md): `plan`, review and `deploy`.

## Raise the load

The sample API has a `/work` endpoint that spends CPU for up to 200 ms per request. It answers 404 unless the service has `LOAD_TEST=enabled`.

```sh
python scripts/load_test.py "https://api.example.com/work?ms=100" \
  --confirm-host api.example.com --workers 20 --seconds 900 \
  --ecs-cluster CLUSTER --ecs-service api
```

The report shows requests per second, errors, p50, p95 and p99 latency, and how many tasks ECS had every 15 seconds. The script only accepts another host when you repeat its name, and it always verifies the certificate.

Target tracking normally needs several minutes: a CloudWatch alarm must first see sustained CPU above the target. Fifteen minutes is a starting point, not a measured value.

## Accept or reject

- [ ] `curl -I http://DOMAIN` returns 301 and `https://` returns 200 with a valid certificate.
- [ ] `openssl s_client -tls1_1 -connect DOMAIN:443` fails.
- [ ] The number of tasks rises above 2 under load and never exceeds 6.
- [ ] Errors stay at or below 1% while tasks are added.
- [ ] The number of tasks returns to 2 after the load stops.
- [ ] `LOAD_TEST` is removed and the resources are deleted.

Save the JSON report and the ECS events as evidence.
