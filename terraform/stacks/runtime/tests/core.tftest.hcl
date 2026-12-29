mock_provider "aws" {
  override_during = plan
}
variables {
  name         = "platform-test"
  region       = "us-east-1"
  account_id   = "111122223333"
  foundation   = { "name" : "platform-test", "region" : "us-east-1", "account_id" : "111122223333", "vpc_id" : "vpc-00112233", "app_subnets" : ["subnet-00112233", "subnet-00112234"], "data_subnets" : ["subnet-00112235", "subnet-00112236"], "edge_subnets" : ["subnet-00112237", "subnet-00112238"], "task_sg" : "sg-00112233", "cluster" : "platform-test", "log_group" : "/ecs/platform-test", "log_group_arn" : "arn:aws:logs:us-east-1:111122223333:log-group:/ecs/platform-test", "registries" : {}, "spot" : false }
  alb          = { "mode" : "off", "certificate_arn" : "", "cidrs" : [], "logging_bucket" : "", "waf_arn" : "", "zone_id" : "", "dns_name" : "", "redirect_http" : false }
  services     = { "api" : { "image" : "111122223333.dkr.ecr.us-east-1.amazonaws.com/platform-test/api@sha256:0000000000000000000000000000000000000000000000000000000000000000", "port" : 8080, "cpu" : 256, "memory" : 512, "architecture" : "X86_64", "desired" : 1, "health_command" : ["CMD", "/usr/bin/python", "/app/health.py"], "health_path" : "/health", "environment" : {}, "secrets" : {}, "secret_kms_arns" : [], "registry_secret" : "", "user" : "65532:65532", "readonly" : true, "spot" : false, "discover" : false, "mount_path" : "" } }
  alarm_topics = []
}
run "private_service_without_alb" {
  command = plan
  assert {
    condition     = length(module.service) == 1 && length(aws_lb.this) == 0
    error_message = "Unrouted services must not create ALBs."
  }
}
run "multiple_services_and_https" {
  command = plan
  variables {
    alb      = { "mode" : "public", "certificate_arn" : "arn:aws:acm:us-east-1:111122223333:certificate/00000000-0000-0000-0000-000000000000", "cidrs" : ["192.0.2.0/24"], "logging_bucket" : "test-access-logs", "waf_arn" : "", "zone_id" : "", "dns_name" : "", "redirect_http" : false }
    services = { "api" : { "image" : "111122223333.dkr.ecr.us-east-1.amazonaws.com/platform-test/api@sha256:0000000000000000000000000000000000000000000000000000000000000000", "port" : 8080, "cpu" : 256, "memory" : 512, "architecture" : "X86_64", "desired" : 1, "health_command" : ["CMD", "/usr/bin/python", "/app/health.py"], "health_path" : "/health", "environment" : {}, "secrets" : {}, "secret_kms_arns" : [], "registry_secret" : "", "user" : "65532:65532", "readonly" : true, "spot" : false, "discover" : false, "mount_path" : "", "route" : { "priority" : 10, "hosts" : [], "paths" : ["/api/*"] }, "scaling" : { "minimum" : 1, "maximum" : 4, "cpu_target" : 60 } }, "worker" : { "image" : "111122223333.dkr.ecr.us-east-1.amazonaws.com/platform-test/api@sha256:0000000000000000000000000000000000000000000000000000000000000000", "port" : 8080, "cpu" : 256, "memory" : 512, "architecture" : "X86_64", "desired" : 1, "health_command" : ["CMD", "/usr/bin/python", "/app/health.py"], "health_path" : "/health", "environment" : {}, "secrets" : {}, "secret_kms_arns" : [], "registry_secret" : "", "user" : "65532:65532", "readonly" : true, "spot" : false, "discover" : false, "mount_path" : "" } }
  }
  assert {
    condition     = length(module.service) == 2 && aws_lb_listener.application[0].protocol == "HTTPS"
    error_message = "Optional HTTPS routing must leave workers independent."
  }
}
run "https_with_redirect" {
  command = plan
  variables {
    alb      = { "mode" : "public", "certificate_arn" : "arn:aws:acm:us-east-1:111122223333:certificate/00000000-0000-0000-0000-000000000000", "cidrs" : ["203.0.113.10/32"], "logging_bucket" : "test-access-logs", "waf_arn" : "", "zone_id" : "", "dns_name" : "", "redirect_http" : true }
    services = { "api" : { "image" : "111122223333.dkr.ecr.us-east-1.amazonaws.com/platform-test/api@sha256:0000000000000000000000000000000000000000000000000000000000000000", "port" : 8080, "cpu" : 256, "memory" : 512, "architecture" : "X86_64", "desired" : 2, "health_command" : ["CMD", "/usr/bin/python", "/app/health.py"], "health_path" : "/health", "environment" : {}, "secrets" : {}, "secret_kms_arns" : [], "registry_secret" : "", "user" : "65532:65532", "readonly" : true, "spot" : false, "discover" : false, "mount_path" : "", "route" : { "priority" : 10, "hosts" : [], "paths" : ["/*"] }, "scaling" : { "minimum" : 2, "maximum" : 6, "cpu_target" : 60 } } }
  }
  assert {
    condition     = aws_lb_listener.application[0].port == 443 && aws_lb_listener.application[0].ssl_policy == "ELBSecurityPolicy-TLS13-1-2-2021-06"
    error_message = "The application must answer on HTTPS with TLS 1.2 or newer."
  }
  assert {
    condition     = aws_lb_listener.redirect[0].port == 80 && aws_lb_listener.redirect[0].default_action[0].redirect[0].status_code == "HTTP_301"
    error_message = "HTTP must only redirect to HTTPS."
  }
  assert {
    condition     = toset([for rule in aws_vpc_security_group_ingress_rule.clients : rule.from_port]) == toset([80, 443]) && alltrue([for rule in aws_vpc_security_group_ingress_rule.clients : rule.cidr_ipv4 == "203.0.113.10/32"])
    error_message = "Only the configured client may reach the two listeners."
  }
}
run "public_mode_without_certificate_is_rejected" {
  command = plan
  variables {
    alb      = { "mode" : "public", "certificate_arn" : "", "cidrs" : ["203.0.113.10/32"], "logging_bucket" : "test-access-logs", "waf_arn" : "", "zone_id" : "", "dns_name" : "", "redirect_http" : false }
    services = { "api" : { "image" : "111122223333.dkr.ecr.us-east-1.amazonaws.com/platform-test/api@sha256:0000000000000000000000000000000000000000000000000000000000000000", "port" : 8080, "cpu" : 256, "memory" : 512, "architecture" : "X86_64", "desired" : 1, "health_command" : ["CMD", "/usr/bin/python", "/app/health.py"], "health_path" : "/health", "environment" : {}, "secrets" : {}, "secret_kms_arns" : [], "registry_secret" : "", "user" : "65532:65532", "readonly" : true, "spot" : false, "discover" : false, "mount_path" : "", "route" : { "priority" : 10, "hosts" : [], "paths" : ["/*"] } } }
  }
  expect_failures = [terraform_data.contract]
}
run "cpu_scaling_limits" {
  command = plan
  module {
    source = "../../modules/service"
  }
  variables {
    short_name      = "api"
    cluster         = "platform-test"
    subnets         = ["subnet-00112233", "subnet-00112234"]
    security_groups = ["sg-00112233"]
    log_group       = "/ecs/platform-test"
    log_group_arn   = "arn:aws:logs:us-east-1:111122223333:log-group:/ecs/platform-test"
    image           = "111122223333.dkr.ecr.us-east-1.amazonaws.com/platform-test/api@sha256:0000000000000000000000000000000000000000000000000000000000000000"
    port            = 8080
    cpu             = 256
    memory          = 512
    architecture    = "X86_64"
    desired         = 2
    spot            = false
    health_command  = ["CMD", "/usr/bin/python", "/app/health.py"]
    environment     = {}
    secrets         = {}
    secret_kms_arns = []
    registry_secret = ""
    user            = "65532:65532"
    readonly        = true
    target_arn      = null
    namespace       = null
    scaling         = { minimum = 2, maximum = 6, cpu_target = 60 }
    volume          = null
  }
  assert {
    condition     = aws_appautoscaling_target.ecs[0].min_capacity == 2 && aws_appautoscaling_target.ecs[0].max_capacity == 6 && length(aws_ecs_service.fixed) == 0
    error_message = "Scaling must stay within the configured limits."
  }
  assert {
    condition     = aws_appautoscaling_policy.cpu[0].target_tracking_scaling_policy_configuration[0].target_value == 60 && aws_appautoscaling_policy.cpu[0].target_tracking_scaling_policy_configuration[0].predefined_metric_specification[0].predefined_metric_type == "ECSServiceAverageCPUUtilization"
    error_message = "The service must follow average CPU."
  }
}
