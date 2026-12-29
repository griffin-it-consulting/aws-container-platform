# Validation

## HTTPS, autoscaling and load preparation — 2026-12-29

Local run on Windows, Python 3.10 and Terraform 1.17.1. No AWS session was used.

| Check | Result |
| --- | --- |
| Python and HTTP | 21 tests passed |
| Terraform with a simulated provider | 12 tests passed, including TLS policy, redirect, scaling limits and the OIDC subject |
| Checkov 3.2.495 | No findings outside the six in the baseline |
| Load on `/health`, 10 clients, 100 requests per second, 15 s | 1,495 requests, no errors, p95 22.4 ms |
| Load on `/work?ms=20`, 10 clients, 10 s | 277 requests, no errors, p95 550.2 ms |

The load numbers come from one laptop talking to itself. They show that the tool works, not what Fargate can handle. The first run found that the sample API refused connections with ten clients, because Python's default listen queue is 5. That is fixed and has its own test. The [AWS procedure](docs/HTTPS-AND-LOAD-TEST.md) is still pending.

## AWS test — 2026-12-26

Commit `856134d` was deployed with Terraform from AWS CloudShell in the author's own account, in us-east-1, then tested and deleted the same day. The test covered the network and the sample service, in the HTTP demo mode and open to two addresses only. 50 resources were created and 50 deleted.

**Differences from the published code.** The test copy used local state and turned off the deletion protections so that everything could be removed. It ran the HTTP demo mode instead of HTTPS.

| What was tested | Result |
| --- | --- |
| Service | Two Fargate containers running, both healthy behind the load balancer |
| Image | Built, stored in ECR and started by its exact digest |
| Responses | `/`, `/health` and `/ready` returned 200. An unknown path returned 404 |
| Removal | 50 resources created and 50 deleted |

**Not tested in AWS**

- HTTPS on the load balancer.
- The bootstrap, RDS databases, EFS storage or NAT.
- GitHub sign-in to AWS (OIDC). The AWS delivery and packaging workflows have no recorded runs.
- Automatic scaling, failure of an Availability Zone, and return to a previous version.
- Backup and recovery of data.

The cost of the test was not measured. [Screenshots](README.md#tested-in-aws)

## Local run, 4 December 2026

Local execution used Windows x86-64, Python 3.10.11 and Terraform 1.17.1. AWS provider 6.3.0 is pinned by the previously verified cross-platform lock. Infrastructure tests used an isolated local provider mirror, backend-disabled init and a mock AWS provider. No live AWS identity or API was used.

| Check | Result |
| ---- | ---- |
| Python / HTTP | 11 tests passed, including negative configuration, deployment gate, package integrity and loopback HTTP readiness. |
| Terraform | Format, init and validate passed. Six tests passed across Bootstrap, Foundation, Data and Runtime, including private ECS, optional storage and HTTPS with separate worker routing. |
| Ruff, TFLint, Gitleaks, actionlint | Passed. |
| Bash and PowerShell | Syntax checks passed. Linux installer execution was not tested natively. |
| JSON Schema, profiles and documentation | Passed. The configuration loader validates YAML and schema. Checked 22 Markdown files for resolved relative links. |
| Trivy | Dockerfile and assembled reference-image archive passed at high/critical thresholds. Linux Docker Engine was unavailable. No Docker build, Docker run or hosted workflow was executed in this local run; see the hosted run below. |
| Syft | SPDX 2.3 source inventory generated from the project, with 26 packages/components. |
| Checkov | 164 checks passed, six failed, zero skips, zero parsing errors. CI accepts only these six documented findings through [a baseline](security/checkov-baseline.json); any new finding still fails. |
| Distribution | See the package and clean-install verification evidence beside the ZIP in `dist`. |

## Hosted run, 25 December 2026

[GitHub Actions run 51781880128](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51781880128) passed the same checks as the run below, with two differences:

- 14 Python and HTTP tests passed. The new one checks that the installer needs no preinstalled package.
- `scripts/install.sh` completed on a clean Ubuntu runner, followed by the `capacity` and `validate` commands. An [earlier run](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51781387369) of this test found that the installer failed on a clean machine because it loaded PyYAML before installing it. That defect is fixed.

## Hosted run, 24 December 2026

[GitHub Actions run 51613917635](https://github.com/griffin-it-consulting/aws-container-platform/actions/runs/51613917635) passed on commit `38856d7`, on Ubuntu 24.04 with Python 3.12.12 and Terraform 1.13.5. No AWS identity or API was used.

| Check | Result |
| ---- | ---- |
| Python / HTTP | 13 tests passed. |
| Terraform | Format, init and validate passed. Six mock tests passed. |
| Ruff, actionlint, TFLint, Gitleaks, Trivy configuration | Passed. |
| Checkov | Passed against the baseline of six documented findings. |
| Reference container | Docker build and Trivy image scan passed at high/critical thresholds. The container started with a read-only filesystem, answered `/ready` and stopped with exit code 0. |

The AWS delivery and packaging workflows have no recorded runs. The `install.sh` script was not part of this run. This run did not test live AWS deployment or image pull from AWS; see the AWS test above. OIDC federation, autoscaling, failover, rollback and data recovery remain untested.

## Remaining Checkov findings

| Rule | Observed issue and response |
| --- | --- |
| CKV_AWS_65 | Container Insights is an explicit cost opt-in. Production buyers can enable it. |
| CKV2_AWS_18 | EFS backup depends on a buyer-supplied AWS Backup vault and role. Configure a plan when EFS retention objectives require it. |
| CKV2_AWS_76 | The ALB can attach a customer-owned regional WAF ACL. Its managed rules need buyer acceptance. |
| CKV_AWS_378 | Target group traffic uses HTTP within VPC security groups. Production ingress uses HTTPS; strict end-to-end TLS needs further runtime work. |
| CKV2_AWS_5 | The shared foundation task security group is attached to ECS at the Runtime stack boundary. Checkov did not trace that attachment across the independent contract; in the AWS test the service ran and answered through the load balancer. |
| CKV_AWS_144 | State versioning and KMS are enabled. Cross-region replication is not provisioned by the bootstrap stack and needs a separate recovery decision. |

RDS findings from the first scan were resolved with enhanced monitoring, IAM database authentication, a query logging parameter group and an explicit forced TLS parameter. Scan results depend on tool versions and advisory feeds. Rules were not suppressed to make the report pass.
