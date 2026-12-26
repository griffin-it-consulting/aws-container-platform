# AWS Container Platform — proposed pilot

[Español](COMMERCIAL-BRIEF.es.md) · [See the demonstration](README.md) · [Compare the AWS demonstrations](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md)

For teams that already have an application in a container and want to run it on AWS.

## What the pilot helps you decide

**Is this application ready to run on AWS, and how much capacity will it reserve?**

1. We choose one service and one image.
2. We agree on how its health is checked, what it receives, what it connects to and whether it stores data.
3. We calculate CPU and memory in normal operation and at the limit.
4. We review the Terraform configuration and write down the risks.

## What you receive

| Deliverable | It is complete when |
| --- | --- |
| Capacity calculation | It shows the minimum, normal and maximum for the service, with its assumptions |
| List of risks | Each point has a severity and a proposal |
| Proposed configuration | It passes validation without connecting to AWS and has assigned owners |

These are proposed deliverables. Final scope, price and dates are agreed in writing before work starts.

## What I need from you

- The image and how to check its health.
- The traffic you expect and whether the application stores data.
- The network you already have in AWS, if any.

Do not send passwords, access keys or customer data. You keep control of your accounts and authorize every change.

## What is tested and what is not

The capacity calculation works locally. In GitHub Actions, 14 Python and HTTP tests, six Terraform mock tests, and the start and stop of the sample container pass. The network and the sample service were deployed once in the author's AWS account, tested over HTTP and deleted the same day. Checkov keeps [six documented findings](VALIDATION.md#remaining-checkov-findings). [Validation record](VALIDATION.md)

## What is not included

Developing your application, migrating data and load testing. Deployment to your account is agreed separately, with scaling and rollback tests.

The pilot does not guarantee savings or compliance with a standard, and it does not include ongoing support or a service-level agreement (SLA). Charges from AWS and other providers belong to the account owner. Commercial use of the code requires a separate agreement.

## Next step

[Contact Emanuel González Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) and include which image you use, how its health is checked, the traffic you expect, whether it stores data and which network you already have.
