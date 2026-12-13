# 15. Restrict Access with Security Groups

[Course index](../../../../README.md)

## Learning objective

Configure application ingress from an approved source CIDR, no inbound SSH and the egress required by the lab.

## Materials

- [security-group.tf](resources/01-security-group.tf.txt) — Complete example security-group configuration to add to the existing Terraform root after matching its VPC resource address.
- [Security-group run steps](resources/02-Security-group-run-steps.txt) — Commands and review points for applying the example without inventing lab-specific input values.

## Check your understanding

The intended client can reach the application port without opening SSH to the instance.

## Next lesson

Next, provision the EC2 runtime and give it a separate, scoped management identity.

## Prerequisite and evidence boundary

Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: intended route and approved client scope. See the [course-wide learner route](../../../../docs/learner-route.md).
