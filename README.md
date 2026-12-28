<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.png" alt="AWS 03/07 · AWS Container Platform" width="100%"></a>

# AWS Container Platform

**How do you verify that an ECS service can receive traffic through its load balancer?**

[![Check status](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-container-platform/actions/workflows/ci.yml)

[Español](README.es.md) · [Test evidence (6)](#tested-in-aws) · [Architecture](#architecture) · [Try it](#try-it) · [Scope](#scope) · [Contact](#contact)

</div>

## Tested in AWS

**Two Fargate tasks** passed their health checks. Both `/health` and `/ready` returned **HTTP 200**.

26 Dec 2026 · AWS CloudShell · `us-east-1` · Base revision [`856134d`](https://github.com/griffin-it-consulting/aws-container-platform/commit/856134da1a27ba1ee9b2e3c9f66c930c5279ec33)

<p><a href="assets/aws-test/01-despliegue-y-pruebas.png">
  <picture>
    <source media="(max-width: 700px)" srcset="assets/evidence-mobile-en.svg">
    <img src="assets/evidence-en.svg" width="100%" alt="Test summary · AWS FARGATE · 2 / 2 healthy targets. /health HTTP 200. /ready HTTP 200. /nada HTTP 404.">
  </picture>
</a></p>

[Original screenshot · 1305 × 755](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/01-despliegue-y-pruebas.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-container-platform) · [Validation record](VALIDATION.md#aws-test--2026-12-26)

<details>
<summary><b>View all 6 original screenshots</b></summary>

**01 · Service health and HTTP responses**

[![CloudShell shows two healthy targets and four HTTP responses after deployment.](assets/aws-test/01-despliegue-y-pruebas.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/01-despliegue-y-pruebas.png)

[PNG · 1305 × 755](assets/aws-test/01-despliegue-y-pruebas.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-container-platform)

**02 · Fargate task health**

[![Fargate task health](assets/aws-test/03-tareas-saludables.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/03-tareas-saludables.png)

[PNG · 1305 × 755](assets/aws-test/03-tareas-saludables.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-container-platform/2)

**03 · Load balancer**

[![Load balancer](assets/aws-test/04-balanceador.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-container-platform/main/assets/aws-test/04-balanceador.png)

[PNG · 1305 × 755](assets/aws-test/04-balanceador.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-container-platform/3)

**More screenshots**

- [ECS service with two tasks](assets/aws-test/02-servicio-ecs.png) · 1305 × 755
- [ECR registry. It also shows the DevSecOps demonstration](assets/aws-test/05-registro-ecr.png) · 1305 × 755
- [Resource cleanup and final checks](assets/aws-test/06-eliminado-y-comprobado.png) · 1305 × 755

</details>

- **Routing** · A missing route returned 404. The image was pinned by ECR digest. [Record](VALIDATION.md#aws-test--2026-12-26)
- **Cleanup** · 50 resources created and 50 removed with Terraform. [Screenshot](assets/aws-test/06-eliminado-y-comprobado.png)
- **Security** · Checkov, Gitleaks and Trivy. The reference report documents 6 failed Checkov checks. [Scan](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005) · [Findings](VALIDATION.md#remaining-checkov-findings)

> **Test boundary.** The test used restricted HTTP. Latency and recovery under load remain unmeasured. [Scope](#scope)

<details>
<summary><b>Results and test conditions</b></summary>

**Both Fargate targets passed the load balancer health check.** The service returned `200` for `/`, `/health` and `/ready`, and `404` for an unknown route. The test used HTTP from two allowed addresses. It did not measure performance under load.

| What was tested | Result |
| --- | --- |
| Service | Two Fargate containers running, both healthy behind the load balancer |
| Image | Built, stored in ECR and started by its exact digest |
| Responses | `/`, `/health` and `/ready` returned 200. An unknown path returned 404 |
| Removal | 50 resources created and 50 deleted |

The test used demo data in the author’s AWS account. The environment was taken down the same day. The validation record lists test-specific settings and cleanup details.

The first line retains part of an earlier policy error. The HTTP checks below it refer to the deployed service.

</details>

### GitHub Actions verification

[Automated checks](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005) · [Security](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/52077167005) · [d3abfd7](https://github.com/griffin-it-consulting/aws-container-platform/commit/d3abfd7a6090dc7040acd0bd846f0f0df33a06c9)

<details>
<summary><b>Reference run and methodology</b></summary>

**GitHub Actions** · [Reference container build, health and shutdown](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51960439846) · [61fc817](https://github.com/griffin-it-consulting/aws-container-platform/commit/61fc817f08a8154fe86893f77ce840157eec055c)

These checks deploy no resources. The CloudShell screenshot records a separate test.

</details>

## Architecture

![Request path · HTTP demo. Test client → Application LB → ECS Fargate. Image delivery · pinned digest. Amazon ECR → Amazon ECS → Fargate.](assets/architecture-en.svg)

**What does a healthy response establish?** The load balancer reported two healthy targets. Health and readiness returned `200`. Capacity under load remains unmeasured.

**Next validation.** Remove one task in staging and record errors, p95 latency and recovery time while ECS replaces it.

[Architecture view](assets/architecture-en.svg) · [Source](terraform/stacks/runtime/main.tf) · [Integration](terraform/modules/service/main.tf) · [Related screenshot](assets/aws-test/03-tareas-saludables.png)

The containers run on Amazon ECS Fargate, in private subnets and without public IP addresses. Users reach them through an optional load balancer, which can use HTTPS, a domain name and a web application firewall. A PostgreSQL database (RDS) and shared files (EFS) are optional and are kept in separate subnets.

[12 diagrams](architecture/diagrams/README.md) · [Design decisions](ARCHITECTURE-DECISIONS.md) · [Threat model](architecture/threat-model/README.md) · [Overview](architecture/diagrams/high-level.png)

<details>
<summary><b>Technical details</b></summary>

- **Network.** A new VPC across two or three Availability Zones, or your existing subnets. Outbound access through VPC endpoints, one NAT gateway per zone, or your own route.
- **Images.** Amazon ECR or an external registry, pinned by digest. Linux X86_64 and ARM64 settings.
- **Deployment.** Rolling updates with the ECS circuit breaker. Returning to an earlier image requires a new, explicitly approved plan.
- **Scaling.** Independent for each service. Terraform owns fixed capacity. For scaled services, Terraform owns the limits and the scaling target owns the desired count.
- **Permissions.** Separate execution and task roles for each service. GitHub Actions access through OIDC, with IAM policies supplied by the account owner.
- **Operations.** CloudWatch logs and optional alarms, Container Insights and AWS Backup.
- **Profiles.** `starter` (one service), `professional` (several services with scaling) and `enterprise` (longer log retention and separate environments) are starting configurations for the same code.
- **Integration.** Can use the outputs of [AWS Secure Cloud Foundation](https://github.com/griffin-it-consulting/aws-secure-cloud-foundation) and image digests from [AWS DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform).

[Terraform](terraform/README.md) · [Operations](docs/OPERATIONS.md) · [Tool versions and hashes](versions.lock) · [AWS Well-Architected alignment](docs/WELL-ARCHITECTED.md)

| Folder | Contents |
| --- | --- |
| [container_platform](container_platform/) | Command-line tool: configuration, capacity, delivery and packaging |
| [terraform](terraform/) | Four stacks and shared modules |
| [examples](examples/) | Sample HTTP application and configurations |
| [tests](tests/) | Configuration, safety, HTTP and packaging tests |
| [workflows](.github/workflows/) | Automated checks, packaging and AWS delivery |

</details>

<details>
<summary><b>Problem, decisions and deliverables</b></summary>

## The problem

Your application already runs in a container and you want to run it on AWS. Before approving that, someone has to answer:

- How much CPU and memory will it reserve on a normal day, and at its limit?
- What will be reachable from the Internet, and what stays private?
- Who can change it, and how do you return to the previous version?
- Which resources will appear on the AWS bill?

When the answers live only in someone's head or in the AWS console, they are hard to review.

## What this demonstration delivers

It is a worked example, using a sample application, of how those decisions can be written down, checked and discussed before anything is created in AWS.

| Question | What you can look at |
| --- | --- |
| How much capacity? | A report of the minimum, desired and maximum tasks, CPU and memory for each service |
| What is exposed? | Terraform code that keeps containers in private subnets, with an optional load balancer in front |
| Who changes what? | Four separate Terraform stacks: state storage, shared infrastructure, data and running services |
| How are changes controlled? | Images pinned to an exact version, and deployments that require approval of one specific plan |
| What will it cost? | A [cost estimate](COST-ESTIMATION.md) with its assumptions and what it leaves out |
| What is still open? | [Six security findings](VALIDATION.md#remaining-checkov-findings), listed rather than hidden |

</details>

## Try it

Calculate CPU and memory for the sample services, then validate the configuration locally.

<details>
<summary><b>Run the local test step by step</b></summary>

Everything here runs on your computer. You need Git and Python 3.10–3.14. No AWS account is needed and nothing is created in AWS.

**Windows (PowerShell)**

```powershell
git clone https://github.com/griffin-it-consulting/aws-container-platform.git
cd aws-container-platform
.\scripts\install.ps1
.\.venv\Scripts\python.exe -m container_platform capacity --config examples/multi-service/platform.yaml
.\.venv\Scripts\python.exe -m container_platform validate
```

If PowerShell blocks the installer, run `powershell -ExecutionPolicy Bypass -File .\scripts\install.ps1`. It applies only to that command.

**Linux (Bash)**

```bash
git clone https://github.com/griffin-it-consulting/aws-container-platform.git
cd aws-container-platform
bash scripts/install.sh
.venv/bin/python -m container_platform capacity --config examples/multi-service/platform.yaml
.venv/bin/python -m container_platform validate
```

The `capacity` command reads an example with three fictitious services. Its totals are:

| | Tasks | CPU units | Memory |
| --- | ---: | ---: | ---: |
| Normal operation | 5 | 1,280 | 2,560 MiB |
| At the configured limit | 9 | 2,304 | 4,608 MiB |

1,024 CPU units equal one vCPU. These figures are what the configuration reserves. They do not include the extra tasks that run briefly during an update, real usage, or prices.

The `validate` command checks the configuration and runs the Python tests. To change the example, or to use your own container, see the [full quick start](QUICKSTART.md) and the [configuration guide](docs/CONFIGURATION.md#bring-your-own-container).

</details>

## Scope

[Full validation record](VALIDATION.md) · Coverage, risks and open checks

<details>
<summary><b>Coverage, previous checks and limitations</b></summary>

**This is a demonstration with fictitious data.** The application, service names and configurations are examples. They do not come from a client, and this repository reports no client results.

**What was checked.** On [25 December 2026](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51781880128), GitHub Actions passed:

- 14 Python and HTTP tests, and six Terraform tests with a simulated AWS provider.
- Installation on Linux with `install.sh` on a clean machine.
- Code, secret and vulnerability scans.
- Building the sample container, starting it, checking that it responds, and stopping it.

The same checks run on every change.

**What remains open.** Checkov, a Terraform security scanner, reports 164 checks passed and six failed, with none skipped. The automated check accepts only those [six documented findings](VALIDATION.md#remaining-checkov-findings) and fails on any new one.

**What has not been tested in AWS**

- HTTPS on the load balancer.
- The bootstrap, RDS databases, EFS storage or NAT.
- GitHub sign-in to AWS (OIDC). The AWS delivery and packaging workflows have no recorded runs.
- Automatic scaling, failure of an Availability Zone, and return to a previous version.
- Backup and recovery of data.

**Other limits**

- Blue/green deployment and image signing (Cosign) are not included.
- The versions of the Python scanners are fixed, but those of their own dependencies are not. Results may vary over time.
- Sizing, availability, security and recovery have to be tested with your application, in your account, before production use.

**Costs and safety.** Running it locally creates no AWS charges. The tool starts in Development Mode, which blocks AWS operations before it uses credentials. Deploying it would create charges for the account owner: read the [cost estimate](COST-ESTIMATION.md), [security notes](SECURITY.md) and [deployment guide](docs/DEPLOYMENT.md) first. Plans that delete or replace resources are rejected and need a separate recovery procedure.

</details>

## Contact

Start with one service, its peak traffic and a latency target.

**[Request a review](https://griffin-it-consulting.github.io/?lang=en#contacto)** · [Email](mailto:emanuelgm1998@gmail.com)

[Proposed pilot](COMMERCIAL-BRIEF.md) · [What the code covers](PRODUCT.md) · [Compare solutions](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md) · [Version 1.0.0 (pre-release)](https://github.com/griffin-it-consulting/aws-container-platform/releases/tag/v1.0.0)

**License.** [Evaluation only](LICENSE). You may read the code and try it in order to evaluate it. Commercial use, production use and redistribution require a written agreement with the author. This is not an open source license.

Scope, price and support are agreed separately. This repository includes no managed service or service-level agreement (SLA). The project is independent and is not affiliated with or endorsed by AWS.

## Author

**Emanuel G.Michea** · [GitHub](https://github.com/griffin-it-consulting) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/?lang=en)

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

<p>
<a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly"><img src="assets/credly.png" alt="Credly by Pearson" height="17" align="middle"></a>
</p>

---

<div align="center">

[02 · DevSecOps Platform](https://github.com/griffin-it-consulting/aws-devsecops-platform) &nbsp; → &nbsp; **03 / 07** &nbsp; → &nbsp; [04 · Serverless SaaS](https://github.com/griffin-it-consulting/aws-serverless-saas-platform)

</div>
