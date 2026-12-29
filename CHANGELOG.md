# Changelog

## Unreleased

- Added an HTTPS and autoscaling example, a bounded load generator and tests for TLS, redirect and scaling limits.
- The sample API refused connections when ten clients arrived at once. Its listen queue is now 128 instead of 5.
- GitHub roles accept the immutable OIDC subject. The previous trust policy would have rejected tokens from this repository.

## 1.0.0

Initial distribution with private Fargate, staged Terraform, configuration profiles, local mocks, release gates and bilingual onboarding.
