# 32. Detect a Controlled Out-of-Band Change

[Course index](../../../../README.md)

## Learning objective

Detect a console-made lab tag change and compare configuration, state and the actual AWS value.

## Materials

- [Development VPC drift observation record](resources/01-Development-VPC-drift-observation-record.txt) — Capture the three observed values and the normal plan’s proposal without changing state or infrastructure.

## Check your understanding

You can identify a specific difference between declared and actual infrastructure.

## Next lesson

Next, choose deliberately whether Terraform should reverse that change or retain it.

## Prerequisite and evidence boundary

Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: applicable tag baseline and rollback decision. See the [course-wide learner route](../../../../docs/learner-route.md).
