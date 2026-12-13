Terraform on AWS: Build Repeatable Cloud Infrastructure — Lesson 20: Bootstrap the S3 Backend Separately
Resource: bootstrap/README.md
Purpose: Operational record for bucket access decisions, bootstrap-state custody, and separate retention.

# State bucket bootstrap record

This directory is an independent Terraform root. It retains local bootstrap state and must not be included in routine application-root teardown.

## Inventory
- Authorized AWS account ID: [fill from the authorized account]
- Authorized Region: [fill before apply]
- Bucket name: [fill from `terraform output -raw state_bucket_name` after apply]
- Bucket administrator and backup custodian: [name the approved roles or people]

## Access decision
- Restrict administration to approved operators. Identify the approved Terraform identities and the intended state-object paths before granting workload access. Bucket-level public-access blocking does not grant access.
- Review access against the organization's identity and bucket-policy requirements. Do not record credentials here.

## Bootstrap-state custody
- The local `terraform.tfstate` and any backups are excluded from Git. Store a protected backup in approved secure storage: [record location without including a secret or state contents].
- Authorized retriever: [fill in]. Restore approver: [fill in].
- Preserve the bootstrap configuration and its committed `.terraform.lock.hcl` with the repository.

## Retention and retirement
- Keep this bucket and recoverable bootstrap state after application environments are retired.
- Do not add automatic expiry of state versions without an approved recovery and retention decision. Review storage use and retained versions.
- Retire the bucket only under a separate reviewed procedure that inventories remaining state objects and versions, confirms they are no longer required, and approves treatment of the bootstrap state.


Verified course plan date: 2026-11-01