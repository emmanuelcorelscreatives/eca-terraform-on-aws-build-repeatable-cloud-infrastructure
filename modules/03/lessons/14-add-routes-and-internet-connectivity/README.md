# 14. Add Routes and Internet Connectivity

[Course index](../../../../README.md)

## Learning objective

Connect the lab subnet to an internet gateway through a route table and trace its traffic paths.

## Materials

- [network-routing.tf](resources/01-network-routing.tf.txt) — Copy-ready Terraform configuration for the internet gateway, custom route table, IPv4 default route, and subnet association.
- [route-workflow.commands](resources/02-route-workflow.commands.txt) — Run, review, apply, and inspect the routing change from the Terraform repository root.
- [internet-path-checklist](resources/03-internet-path-checklist.txt) — Verify the routing chain and distinguish routing from public addressing and traffic permission.

## Check your understanding

You can trace the route traffic would take and explain why a route alone does not grant access.

## Next lesson

Next, narrow that access to the approved application client range.

## Prerequisite and evidence boundary

Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: VPC/subnet design. See the [course-wide learner route](../../../../docs/learner-route.md).
