# Architecture diagrams

The [overview](../../README.md#architecture) distinguishes tested paths from pending integrations. This catalog covers the wider design, including optional components.

Edit [source.json](source.json) and run `python scripts/generate_diagrams.py` from the repository root. The generator reuses the vector symbols in the checked-in SVGs. Keep those files in place. Export `high-level.svg` to `high-level.png` at 2400 pixels wide after changing the overview.

Symbols from [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/), July 2026. These independent designs are maintained by Griffin IT Consulting.

- High-level AWS architecture · [SVG](high-level.svg) · [Mermaid](high-level.mmd)
- Multi-AZ network · [SVG](multi-az.svg) · [Mermaid](multi-az.mmd)
- ECS runtime · [SVG](ecs-runtime.svg) · [Mermaid](ecs-runtime.mmd)
- Multi-service routing · [SVG](multi-service.svg) · [Mermaid](multi-service.mmd)
- IAM and OIDC · [SVG](iam-oidc.svg) · [Mermaid](iam-oidc.mmd)
- Private connectivity · [SVG](private-connectivity.svg) · [Mermaid](private-connectivity.mmd)
- Terraform stack contracts · [SVG](terraform-stacks.svg) · [Mermaid](terraform-stacks.mmd)
- Reviewed delivery sequence · [SVG](deployment.svg) · [Mermaid](deployment.mmd)
- Application rollback · [SVG](rollback.svg) · [Mermaid](rollback.mmd)
- Observability · [SVG](observability.svg) · [Mermaid](observability.mmd)
- Local installation · [SVG](installation.svg) · [Mermaid](installation.mmd)
- Portfolio integration · [SVG](portfolio-integration.svg) · [Mermaid](portfolio-integration.mmd)
