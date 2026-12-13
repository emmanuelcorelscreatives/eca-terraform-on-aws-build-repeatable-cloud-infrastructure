# 13. Build an Environment-Specific VPC and Subnet

[Course index](../../../../README.md)

## Learning objective

Provision a tagged VPC and subnet with explicit CIDRs suitable for one lab environment.

## Materials

- [network.tf](resources/01-network.tf.txt) — The complete development VPC and subnet configuration to add to the existing Terraform root.
- [Development network check](resources/02-Development-network-check.txt) — A short address and verification record to use before and after applying.

## Check your understanding

The application has its own addressed and tagged network foundation.

## Next lesson

Next, give that subnet the routing needed for the lab's internet-connected runtime.

## Prerequisite and evidence boundary

Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: VPC/subnet CIDR worksheet. See the [course-wide learner route](../../../../docs/learner-route.md).
