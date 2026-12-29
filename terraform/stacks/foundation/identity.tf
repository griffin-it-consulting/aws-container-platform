resource "aws_iam_openid_connect_provider" "github" {
  count          = var.github == null ? 0 : (var.github.existing_oidc_arn == "" ? 1 : 0)
  url            = "https://token.actions.githubusercontent.com"
  client_id_list = ["sts.amazonaws.com"]
}
locals {
  # Newer repositories get immutable owner and repository IDs in the OIDC subject.
  subject_prefix = var.github == null ? "" : (var.github.subject_prefix == "" ? "repo:${var.github.repository}" : var.github.subject_prefix)
  roles = var.github == null ? {} : {
    plan   = "${local.subject_prefix}:ref:refs/heads/${var.github.branch}"
    deploy = "${local.subject_prefix}:environment:${var.github.environment}"
    build  = "${local.subject_prefix}:environment:${var.github.environment}-publish"
  }
}
resource "aws_iam_role" "github" {
  for_each             = local.roles
  name                 = "${var.name}-gha-${each.key}"
  permissions_boundary = var.github.boundary_arn
  assume_role_policy = jsonencode({ Version = "2012-10-17", Statement = [{
    Effect    = "Allow", Action = "sts:AssumeRoleWithWebIdentity",
    Principal = { Federated = var.github.existing_oidc_arn == "" ? aws_iam_openid_connect_provider.github[0].arn : var.github.existing_oidc_arn },
    Condition = { StringEquals = { "token.actions.githubusercontent.com:aud" = "sts.amazonaws.com", "token.actions.githubusercontent.com:sub" = each.value } }
  }] })
  lifecycle {
    precondition {
      condition     = replace(local.subject_prefix, "/@[0-9]+/", "") == "repo:${var.github.repository}"
      error_message = "The subject prefix must belong to github.repository."
    }
  }
}
resource "aws_iam_role_policy_attachment" "platform" {
  for_each   = var.github == null ? {} : { plan = var.github.plan_policy_arn, deploy = var.github.deploy_policy_arn }
  role       = aws_iam_role.github[each.key].name
  policy_arn = each.value
}
resource "aws_iam_role_policy" "publisher" {
  count = var.github == null ? 0 : 1
  role  = aws_iam_role.github["build"].id
  policy = jsonencode({ Version = "2012-10-17", Statement = concat(
    [{ Effect = "Allow", Action = "ecr:GetAuthorizationToken", Resource = "*" }],
    length(local.managed_registries) == 0 ? [] : [{
      Effect   = "Allow", Action = ["ecr:BatchCheckLayerAvailability", "ecr:BatchGetImage", "ecr:CompleteLayerUpload", "ecr:DescribeImages", "ecr:GetDownloadUrlForLayer", "ecr:InitiateLayerUpload", "ecr:PutImage", "ecr:UploadLayerPart"],
      Resource = values(aws_ecr_repository.app)[*].arn
    }]
  ) })
}
output "github_roles" { value = { for name, role in aws_iam_role.github : name => role.arn } }
