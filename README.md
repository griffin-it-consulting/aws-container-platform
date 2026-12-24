<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/griffin-mark.png" alt="Griffin IT Consulting" width="60"></a>

# AWS Container Platform

**Size private ECS Fargate services before committing to a rollout.**

[![Check status](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

AWS Architecture Series 03/07 &nbsp;·&nbsp; Engineering candidate 1.0.0 &nbsp;·&nbsp; Architecture V3 &nbsp;·&nbsp; [Español](README.es.md)

[Architecture](#architecture) &nbsp;·&nbsp; [Quick start](#quick-start) &nbsp;·&nbsp; [Validation](#security-and-assurance) &nbsp;·&nbsp; [Commercial enquiries](#delivery-and-commercial-enquiries)

</div>

A buyer-operated Amazon ECS Fargate platform for APIs, web applications and workers. One YAML configuration controls private networking, immutable container releases, routing and scaling. Four Terraform stacks separate the lifetime of shared infrastructure, persistent data and running services.

**Delivery status:** implemented runtime infrastructure and local tooling. Six Checkov findings and live AWS acceptance remain open. [Validation and limitations](VALIDATION.md)

## Architecture

![High-level AWS architecture with private Fargate, a controlled delivery plane and optional data](architecture/diagrams/high-level.png)

Route 53 resolves the optional hostname. ACM supplies the ALB listener certificate, and an optional regional WAF ACL attaches to the ALB. ECS tasks run in private application subnets. Optional RDS and EFS use isolated data subnets. GitHub Actions belongs to the delivery plane.

[12 architecture diagrams](architecture/diagrams/README.md) · [Architecture decisions](ARCHITECTURE-DECISIONS.md) · [Threat model](architecture/threat-model/README.md)

## Quick start

From the project root, use Python 3.10–3.14. The installer is workspace-local.

**PowerShell**

```powershell
.\scripts\install.ps1
.\.venv\Scripts\python.exe -m container_platform configure --profile starter
.\.venv\Scripts\python.exe -m container_platform validate
```

**Bash**

```bash
bash scripts/install.sh
.venv/bin/python -m container_platform configure --profile starter
.venv/bin/python -m container_platform validate
```

[Full quick start](QUICKSTART.md) · [Bring your own container](docs/CONFIGURATION.md#bring-your-own-container) · [Future buyer deployment](docs/DEPLOYMENT.md)

## Business value

For SaaS teams, application owners and cloud consultants who want a repeatable ECS Fargate runtime for their own containers. The platform separates application releases from shared infrastructure and persistent data ownership.

| Team need | Delivered mechanism | Practical value |
| --- | --- | --- |
| A common runtime for multiple applications | One configuration contract with independent service settings | Review routing, sizing and release inputs consistently. |
| Controlled container changes | Immutable image digests, rolling updates and circuit-breaker configuration | Make the intended application revision explicit in delivery and recovery. |
| Adaptation to an existing AWS estate | Managed or external networking, registry and data references | Define which resources the platform creates and which the buyer retains. |

Teams bring their own application image. Production sizing, availability, security acceptance and operational ownership are established for each customer environment.

### How much capacity does this configuration reserve?

The sample API reserves one task, 256 CPU units and 512 MiB. The report separates minimum, desired and maximum capacity by service and across the stack. It excludes temporary rollout overlap, observed utilization and pricing.

**Run locally** · Python 3.10–3.14 with [requirements.txt](requirements.txt) · [Implementation](container_platform/capacity.py) · [Tests](tests/test_capacity.py)

```sh
python -m container_platform capacity --config config/platform.example.yaml
```

## Capabilities

- **Private networking.** Multi-AZ VPC or buyer-provided subnet IDs, with endpoints, zonal NAT or existing egress. The task ENIs remain private.
- **Container delivery.** Managed or external registries, Linux X86_64 and ARM64 workload settings, independent services, digest pinning, rolling deployments and circuit breaker.
- **Routing.** Optional internal or internet-facing ALB, HTTPS through ACM, host and path rules, IP target groups, opt-in Route 53 and WAF association.
- **Storage.** Optional RDS PostgreSQL and EFS with separate Terraform state, encryption and AWS Backup integration.
- **Operations.** Separate execution and task roles, OIDC with buyer-owned policies, CloudWatch telemetry, autoscaling and verified-digest rollback.

The implementation uses Python, Terraform, GitHub Actions, Docker, Trivy, Checkov, Gitleaks, TFLint and Syft. [Versions and hashes](versions.lock) · [Terraform engineering](terraform/README.md)

## Profiles and integration

| Profile | Default shape | Intended use |
| --- | --- | --- |
| Starter | One service with one task, rolling updates, optional routes | Initial application with a small footprint |
| Professional | Multiservice configuration, per-service scaling and opt-in HTTPS/data | SaaS and production teams |
| Enterprise | Shared core, longer log retention, independent environment states and governance options | Multiple controlled environments |

All profiles start in Development Mode. Cost-bearing services are selected explicitly. The four integration modes are standalone, customer infrastructure, AWS Secure Cloud Foundation outputs and AWS DevSecOps Platform release digests. [Configuration and ownership](docs/CONFIGURATION.md) · [Costs](COST-ESTIMATION.md)

## Security and assurance

**On every change:** GitHub Actions runs 13 Python/HTTP tests, Terraform mock tests, security scanners and a container start and stop check. [See the results](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

Development Mode blocks AWS operations before credentials or subprocesses are used. Local Terraform checks use a disabled backend and mock AWS providers. Future AWS delivery uses an exact account, region, environment, source and plan digest. Destructive plans require separate recovery procedures. [Controls](SECURITY.md) · [Validation](VALIDATION.md) · [AWS Well-Architected alignment](docs/WELL-ARCHITECTED.md)

The recorded local run passed **11 Python/HTTP tests** and **six Terraform mock tests**. Ruff, TFLint, Gitleaks and actionlint passed. Checkov recorded **164 passes and six failures**, with no skips. CI accepts only those [six documented findings](security/checkov-baseline.json); any new one fails. The native Linux installer and live AWS deployment remain untested. [Recorded evidence and findings](VALIDATION.md)

Scaling is independent per service. Fixed capacity is Terraform-owned. For scaled services, the scaling target owns desired count while Terraform owns its bounds. Recovering an image requires a new, explicitly approved plan. [Operational trade-offs](docs/OPERATIONS.md)

## Repository map

<details>
<summary><b>Show the folders</b></summary>

| Path | Purpose |
| --- | --- |
| [container_platform](container_platform/) | Installer, configuration, release orchestration and ZIP |
| [terraform](terraform/) | Four separately managed stacks and shared modules |
| [workflows](.github/workflows/) | CI, release candidate packaging and protected plan/apply |
| [examples](examples/) | Reference HTTP app, single service and multiservice configurations |
| [tests](tests/) | Local HTTP, configuration, safety and package checks |

</details>

## Delivery and commercial enquiries

[Commercial brief and proposed pilot](COMMERCIAL-BRIEF.md) · [Compare the AWS solutions](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md)

[Download the engineering candidate](https://github.com/griffin-it-consulting/aws-container-platform/releases/tag/v1.0.0) · [Commercial scope](PRODUCT.md) · [Engineering report](FINAL-ENGINEERING-REPORT.md) · [License status](LICENSE)

To scope the pilot, [contact Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) with the image digest, health-check endpoint, traffic expectations, persistence needs and existing network references. Licensing, implementation, pricing and support are agreed separately; this repository includes no managed service or SLA.

<details>
<summary><b>What is included and what remains to be agreed</b></summary>

The v1.0.0 engineering candidate packages the runtime source and operating documentation for technical evaluation and a scoped implementation engagement.

| Included in this edition | To agree and validate for production |
| --- | --- |
| Python CLI, configuration profiles and integration examples | Application compatibility, image provenance and onboarding |
| Four Terraform stacks, reusable modules and delivery workflows | Network/IAM integration, service sizing and live deployment |
| Optional routing, data, scaling and telemetry configuration | Cost selections, security findings and recovery objectives |
| Editable diagrams, tests, runbooks and checksum-based packaging | License, operational handover and support responsibilities |

**Evaluation path:** validate a profile → map your container and existing resources → review security and cost decisions → agree a deployment and recovery acceptance plan.

The deterministic ZIP includes source, Terraform, documentation, tests, editable diagrams, a per-file SHA-256 manifest and SPDX inventory when supplied. Release assets are versioned snapshots. Final commercial use and redistribution terms require agreement with the owner.

</details>

## Author and credentials

**Emanuel González Michea** &nbsp;·&nbsp; [GitHub](https://github.com/griffin-it-consulting) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" height="40" alt="AWS Certified Developer – Associate" title="AWS Certified Developer – Associate"></a> &nbsp; <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" height="40" alt="CompTIA Security+ ce" title="CompTIA Security+ ce"></a>

<div align="center">

← [02 DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform) &nbsp;·&nbsp; [Full series](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/README.en.md#aws-architecture-series) &nbsp;·&nbsp; [04 Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform) →

</div>
