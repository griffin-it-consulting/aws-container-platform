<img src="assets/banner.png" alt="Griffin IT Consulting™ · AWS SERIES 03 / 07 · Container Platform · Private containers · ECS Fargate · ALB · ECR · Emanuel G. Michea" width="100%">

# Private containers on ECS Fargate with Terraform

[Español](README.es.md) · [![Checks](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

- **Problem:** publish a containerized application without exposing its servers or losing track of which version runs.
- **What I built:** the network, image registry, service and load balancer, plus a tool that reviews every plan before it is applied.
- **Technologies:** Terraform, ECS Fargate, Application Load Balancer, ECR, Python and GitHub Actions.
- **Result:** on AWS, 2 of 2 containers were healthy and answered correctly. 50 resources were created and all 50 were deleted.
- **Limit:** it was a short HTTP test, open to two addresses. HTTPS, autoscaling and load have not been tested in AWS.

<a id="architecture"></a>

## What was deployed and what is missing

![One Application Load Balancer routes HTTP to two private Fargate tasks. ECR supplies an image pinned by digest. HTTPS and scaling are separate options.](assets/architecture-en.svg)

The diagram shows the two-zone design. The test confirmed two healthy targets. The next step is to measure recovery under load.

[Open full size](assets/architecture-en.svg) · [Detailed views](architecture/diagrams/README.md) · [Implementation](terraform/stacks/runtime/main.tf) · [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)

<a id="tested-in-aws"></a>

## Tested in AWS

[![CloudShell shows two healthy targets and four HTTP responses after deployment](assets/evidence-1920/01-despliegue-y-pruebas.png)](assets/evidence-full-hd/01-despliegue-y-pruebas.png)

[Full HD · 1920 × 1080](assets/evidence-full-hd/01-despliegue-y-pruebas.png) · [No margins](assets/evidence-1920/01-despliegue-y-pruebas.png) · [Original](assets/aws-test/01-despliegue-y-pruebas.png) · [4K](assets/aws-test-4k/01-despliegue-y-pruebas.png)

<details>
<summary>View all 6 screenshots and resolutions</summary>

The enlargements preserve the original content. The Full HD version adds margins to avoid cropping.

| Screenshot | Full HD | No margins | Original | 4K |
| --- | --- | --- | --- | --- |
| 01 · Service availability | [Full HD](assets/evidence-full-hd/01-despliegue-y-pruebas.png) | [1920 × 1111](assets/evidence-1920/01-despliegue-y-pruebas.png) | [Original](assets/aws-test/01-despliegue-y-pruebas.png) | [4K](assets/aws-test-4k/01-despliegue-y-pruebas.png) |
| 02 · Running tasks | [Full HD](assets/evidence-full-hd/03-tareas-saludables.png) | [1920 × 1111](assets/evidence-1920/03-tareas-saludables.png) | [Original](assets/aws-test/03-tareas-saludables.png) | [4K](assets/aws-test-4k/03-tareas-saludables.png) |
| 03 · Service traffic entry point | [Full HD](assets/evidence-full-hd/04-balanceador.png) | [1920 × 1111](assets/evidence-1920/04-balanceador.png) | [Original](assets/aws-test/04-balanceador.png) | [4K](assets/aws-test-4k/04-balanceador.png) |
| 04 · Running service | [Full HD](assets/evidence-full-hd/02-servicio-ecs.png) | [1920 × 1111](assets/evidence-1920/02-servicio-ecs.png) | [Original](assets/aws-test/02-servicio-ecs.png) | [4K](assets/aws-test-4k/02-servicio-ecs.png) |
| 05 · Container registry | [Full HD](assets/evidence-full-hd/05-registro-ecr.png) | [1920 × 1111](assets/evidence-1920/05-registro-ecr.png) | [Original](assets/aws-test/05-registro-ecr.png) | [4K](assets/aws-test-4k/05-registro-ecr.png) |
| 06 · Cleanup and verification | [Full HD](assets/evidence-full-hd/06-eliminado-y-comprobado.png) | [1920 × 1111](assets/evidence-1920/06-eliminado-y-comprobado.png) | [Original](assets/aws-test/06-eliminado-y-comprobado.png) | [4K](assets/aws-test-4k/06-eliminado-y-comprobado.png) |

[Test archive](docs/DETAILS.md#aws-4k)

</details>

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

Source available [for evaluation only](LICENSE). It is not an open source license.

---

<a name="credentials"></a>
<p>
  <strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; <sub>Cloud Engineer</sub><br>
  <sub>
    <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/credentials/aws-developer-associate.png" height="30" width="30" align="middle" alt="">&nbsp;AWS Certified Developer – Associate</a><br>
    <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/credentials/comptia-security-plus.png" height="30" width="30" align="middle" alt="">&nbsp;CompTIA Security+ ce</a><br>
    <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/credentials/amd-rocm-associate.png" height="30" width="30" align="middle" alt="">&nbsp;AMD ROCm Certified Associate</a>
  </sub>
</p>
<p>
  <sub><a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/"><img src="assets/credentials/linkedin.svg" height="22" width="22" align="middle" alt="">&nbsp;LinkedIn</a>&nbsp;&nbsp;&nbsp;<a href="mailto:emanuelgm1998@gmail.com"><img src="assets/credentials/email.svg" height="19" width="19" align="middle" alt="">&nbsp;Email</a></sub>
</p>
