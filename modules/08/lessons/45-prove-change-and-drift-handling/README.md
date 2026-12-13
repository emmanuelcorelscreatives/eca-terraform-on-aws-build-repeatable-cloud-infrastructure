# 45. Prove Change and Drift Handling

[Course index](../../../../README.md)

## Learning objective

Demonstrate a development-only change, staging independence and a documented drift reconciliation.

## Materials

- [change-and-drift-evidence](resources/01-change-and-drift-evidence.txt) — Record the observed environment-isolation and drift-reconciliation evidence without storing state or saved plan files.
- [change-and-drift-commands](resources/02-change-and-drift-commands.txt) — Provide the ordered Bash command sequence used in the demonstration; resource addresses and identifiers must come from actual output.

## Clean-checkout exercise

Use the [file-only capstone handover](../48-final-project-demonstrate-repeatability-and-handover/resources/05-Offline-capstone-handover.md). The original downloads are separately authorized live-track references, not instructions to run in this exercise.

## Check your understanding

Review the dev EC2 tag and rollback case without assuming staging independence or observed drift.

## Next lesson

Next, prepare a destroy plan that makes every proposed deletion visible before execution.

## Prerequisite and evidence boundary

Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: baseline/tag-change and drift decision records. See the [course-wide learner route](../../../../docs/learner-route.md).
