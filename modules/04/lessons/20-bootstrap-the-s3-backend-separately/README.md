# 20. Bootstrap the S3 Backend Separately

[Course index](../../../../README.md)

## Learning objective

Create a dedicated S3 state bucket from an independent bootstrap root with documented controls and bootstrap-state retention.

## Materials

- [bootstrap/main.tf](resources/01-bootstrap-main.tf.txt) — Complete independent Terraform root for the dedicated state bucket and its safeguards.
- [bootstrap/terraform.tfvars.example](resources/02-bootstrap-terraform.tfvars.example.txt) — Copy to bootstrap/terraform.tfvars and replace both values as appropriate before planning.
- [bootstrap/.gitignore](resources/03-bootstrap-.gitignore.txt) — Exclude local bootstrap state and generated files without excluding the provider lock file.
- [bootstrap/README.md](resources/04-bootstrap-README.md) — Operational record for bucket access decisions, bootstrap-state custody, and separate retention.

## Clean-checkout exercise

Use the [offline state-custody workshop](../24-workshop-document-state-recovery/resources/02-Offline-state-custody-workshop.md) for this lesson. Original downloads above are live-track references, not commands to run in the fresh checkout.

## Check your understanding

Identify the bootstrap owner, retention decision and declared controls; do not claim a bucket exists.

## Next lesson

Next, configure native S3 locking and the access needed for state and lock files.

## Clean-checkout reference

Compare the independent bootstrap root and its mocked bucket-control assertions with the original example. See the [reference lab guide](../../../../docs/reference-lab.md).

## Prerequisite and evidence boundary

Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: separate bootstrap boundary and retention decision. See the [course-wide learner route](../../../../docs/learner-route.md).
