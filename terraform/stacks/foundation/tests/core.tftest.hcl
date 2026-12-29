mock_provider "aws" {
  override_during = plan
}
variables {
  name                   = "platform-test"
  region                 = "us-east-1"
  account_id             = "111122223333"
  network                = { "cidr" : "10.42.0.0/16", "azs" : ["us-east-1a", "us-east-1b"], "connectivity" : "endpoints", "enable_public" : false, "flow_logs_bucket_arn" : "" }
  registries             = { "api" : "" }
  log_kms_arn            = "arn:aws:kms:us-east-1:111122223333:key/00000000-0000-0000-0000-000000000000"
  log_retention          = 30
  container_insights     = false
  enable_service_connect = false
  enable_spot            = false
}
run "endpoints_only" {
  command = plan
  assert {
    condition     = length(aws_vpc_endpoint.private) == 4 && length(aws_vpc_endpoint.s3) == 1 && length(aws_ecr_repository.app) == 1
    error_message = "Endpoint deployment and registry must be selected correctly."
  }
}
run "github_roles_trust_exact_subjects" {
  command = plan
  variables {
    github = {
      repository      = "example/platform", branch = "main", environment = "staging", boundary_arn = "arn:aws:iam::111122223333:policy/boundary", existing_oidc_arn = "",
      plan_policy_arn = "arn:aws:iam::111122223333:policy/plan", deploy_policy_arn = "arn:aws:iam::111122223333:policy/deploy", subject_prefix = "repo:example@1234/platform@5678"
    }
  }
  assert {
    condition     = local.roles.deploy == "repo:example@1234/platform@5678:environment:staging" && local.roles.build == "repo:example@1234/platform@5678:environment:staging-publish"
    error_message = "Roles must trust the immutable subject that GitHub issues."
  }
}
run "older_repositories_keep_the_plain_subject" {
  command = plan
  variables {
    github = {
      repository      = "example/platform", branch = "main", environment = "staging", boundary_arn = "arn:aws:iam::111122223333:policy/boundary", existing_oidc_arn = "",
      plan_policy_arn = "arn:aws:iam::111122223333:policy/plan", deploy_policy_arn = "arn:aws:iam::111122223333:policy/deploy"
    }
  }
  assert {
    condition     = local.roles.plan == "repo:example/platform:ref:refs/heads/main"
    error_message = "Without a prefix the subject uses the repository name."
  }
}
run "subject_from_another_repository_is_rejected" {
  command = plan
  variables {
    github = {
      repository      = "example/platform", branch = "main", environment = "staging", boundary_arn = "arn:aws:iam::111122223333:policy/boundary", existing_oidc_arn = "",
      plan_policy_arn = "arn:aws:iam::111122223333:policy/plan", deploy_policy_arn = "arn:aws:iam::111122223333:policy/deploy", subject_prefix = "repo:intruder@1234/platform@5678"
    }
  }
  expect_failures = [aws_iam_role.github]
}
