<img src="assets/banner.png" alt="Private containers on ECS Fargate. Emanuel G. Michea, Cloud Engineer" width="100%">

# Private containers on ECS Fargate with Terraform

[Español](README.es.md) · [![Checks](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

- **Problem:** publish a containerized application without exposing its servers or losing track of which version runs.
- **What I built:** the network, image registry, service and load balancer, plus a tool that reviews every plan before it is applied.
- **Technologies:** Terraform, ECS Fargate, Application Load Balancer, ECR, Python and GitHub Actions.
- **Result:** on AWS, 2 of 2 containers were healthy and answered correctly. 50 resources were created and all 50 were deleted.
- **Limit:** it was a short HTTP test, open to two addresses. HTTPS, autoscaling and load have not been tested in AWS.

<a id="architecture"></a>

## What was deployed and what is missing

```mermaid
flowchart LR
    U["Test client"] -->|HTTP, 2 addresses| B["Load balancer"]
    subgraph P[Private subnets]
        T1["Fargate task 1"]
        T2["Fargate task 2"]
    end
    B --> T1 & T2
    E[("ECR, image by<br/>digest")] --> P
    H["HTTPS with ACM"] -.-> B
    A["Autoscaling 2<br/>to 6"] -.-> P
    D[("RDS and EFS")] -.-> P
    G["GitHub Actions<br/>with OIDC"] -.-> E
    classDef proposed stroke-dasharray: 5 5
    class H,A,D,G proposed
```

**Solid line:** deployed and tested on December 26, 2026. **Dashed line:** written in Terraform, not deployed.

<a id="tested-in-aws"></a>

## Tested in AWS

[![CloudShell shows two healthy targets and four HTTP responses after deployment](assets/aws-test/01-despliegue-y-pruebas.png)](assets/aws-test/01-despliegue-y-pruebas.png)

`/`, `/health` and `/ready` returned 200. An unknown path returned 404. [Full record](VALIDATION.md#aws-test--2026-12-26) · [More screenshots](docs/DETAILS.md#tested-in-aws)

## Try it

You do not need an AWS account. On Linux, with Python 3.10 or later:

```bash
git clone https://github.com/griffin-it-consulting/aws-container-platform.git
cd aws-container-platform
bash scripts/install.sh
.venv/bin/python -m container_platform validate
```

[Windows steps](docs/DETAILS.md#try-it)

## Three decisions

**Images by digest, not by tag.** A tag can point to a different image tomorrow. A digest always identifies the same content, and Terraform rejects anything else.

**Containers without a public address.** Only the load balancer receives traffic. AWS services are reached through private endpoints, and NAT is optional because it has a fixed cost.

**A plan that deletes or replaces is not applied.** The tool reviews the saved plan and requires approval of its exact hash. What gets applied is what was reviewed.

## Scope and next steps

The next step is ready and tested without AWS: [HTTPS and autoscaling](examples/https-autoscaling/platform.yaml) settings, and a [load generator](scripts/load_test.py) that measures errors and latency while the number of tasks changes. Run locally, that test found that the sample API refused connections with ten clients. It is fixed.

1. Deploy with a real certificate and run the [load test](docs/HTTPS-AND-LOAD-TEST.md).
2. Remove one task and measure how long ECS takes to replace it.
3. Sign in to AWS from GitHub without permanent keys.

Checkov leaves [6 explained findings](VALIDATION.md#remaining-checkov-findings). There are no performance or cost measurements from AWS.

[Technical detail](docs/DETAILS.md) · [Design decisions](ARCHITECTURE-DECISIONS.md) · [Deployment](docs/DEPLOYMENT.md) · [Operations](docs/OPERATIONS.md)

---

**Emanuel G. Michea** · Cloud Engineer · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Email](mailto:emanuelgm1998@gmail.com)

Source available [for evaluation only](LICENSE). It is not an open source license.
