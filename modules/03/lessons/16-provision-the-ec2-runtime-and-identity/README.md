# 16. Provision the EC2 Runtime and Identity

[Course index](../../../../README.md)

## Learning objective

Provision the documented EC2 runtime with encrypted root storage, IMDSv2 and an appropriate instance profile.

## Materials

- [Runtime Terraform example](resources/01-Runtime-Terraform-example.txt) — A copyable runtime declaration. Replace the example subnet, security-group, and tag references with the addresses already present in your lab root; supply the approved image and instance type when prompted.
- [Runtime review](resources/02-Runtime-review.txt) — Checks to perform against the actual plan and provisioned resources.

## Check your understanding

The runtime has the documented image, storage controls and management identity.

## Next lesson

Next, use the supplied bootstrap template to start a specific application version.

## Prerequisite and evidence boundary

Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: network path and AMI/runtime requirements. See the [course-wide learner route](../../../../docs/learner-route.md).
