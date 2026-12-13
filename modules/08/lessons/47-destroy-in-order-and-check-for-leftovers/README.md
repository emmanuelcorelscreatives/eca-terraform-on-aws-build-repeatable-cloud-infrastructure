# 47. Destroy in Order and Check for Leftovers

[Course index](../../../../README.md)

## Learning objective

Destroy the application environments separately and reconcile the post-destroy AWS inventory.

## Materials

- [Environment teardown reconciliation](resources/01-Environment-teardown-reconciliation.txt) — Record each reviewed apply and reconcile Terraform state with the AWS inventory without confusing retained resources with leftovers.

## Clean-checkout exercise

Use the [file-only capstone handover](../48-final-project-demonstrate-repeatability-and-handover/resources/05-Offline-capstone-handover.md). The original downloads are separately authorized live-track references, not instructions to run in this exercise.

## Check your understanding

Explain the stop on unresolved leftovers or unhealthy staging; file review does not prove retirement.

## Next lesson

Next, assemble the deployment, change, recovery and cleanup evidence into a handover another operator can follow.

## Prerequisite and evidence boundary

Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: separately approved destroy evidence and residual inventory. See the [course-wide learner route](../../../../docs/learner-route.md).
