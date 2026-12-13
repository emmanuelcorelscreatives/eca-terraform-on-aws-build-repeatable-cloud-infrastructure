Terraform on AWS: Build Repeatable Cloud Infrastructure — Lesson 24: Workshop: Document State Recovery
Resource: STATE_RECOVERY.md
Purpose: A reusable state-access and recovery runbook to complete with actual lab evidence.

# State access and recovery runbook

## Identify the state
- AWS account ID and authorized identity: [enter actual values]
- Provider region: [enter actual value]
- Application root and working-copy locations: [enter actual paths]
- S3 backend bucket: [enter actual bucket]
- Exact state object key and workspace, if applicable: [enter actual values]
- Native lock object: [exact state key].tflock
- Recovery coordinator and contact path: [enter actual values]

## Confirm collaboration and pause writes
- Time of check: [enter actual time]
- Working copy A, `terraform state list`: [record addresses or protected evidence location]
- Working copy B, `terraform state list`: [record addresses or protected evidence location]
- Address-by-address comparison: [match / difference and explanation]
- Earlier concurrent-write lock check: [record observed result and evidence location]
- People and automation able to write this key: [identify]
- Active plan or apply, owner, and intended change: [record findings]
- Write pause approved by, started at, and ended at: [record]
- If a lock is unexplained, investigate its owner and process. Do not delete the lock object, bypass locking, or unlock someone else's active run.

## Preserve and inspect
- In Bash, outside the repository, run `umask 077`, then `mkdir -p "$HOME/state-recovery-private"`, then `terraform state pull > "$HOME/state-recovery-private/current.tfstate"`.
- Secure backup location, access owner, and retention or deletion decision: [record without pasting state]
- In Amazon S3, open the configured bucket and exact key; enable `Show versions`.
- Current object version ID and time: [record actual values]
- Candidate version ID, time, and reason for consideration: [record actual values]
- Confirm that each inspected row has the exact state key, not a similarly named object or the `.tflock` key.
- A specific historical version may be downloaded into protected storage for inspection. Do not make it current merely to examine it.

## Compare records with AWS
For each affected managed resource, record: Terraform address; configuration intent; current-state remote ID; candidate-state remote ID or absence; AWS account and region checked; actual AWS ID and observed status; differences; evidence location.

From the initialized application root, run `terraform state list`. Select an actual EC2 instance address, then run `terraform state show "$INSTANCE_ADDRESS"` after setting `INSTANCE_ADDRESS` to that address. Set `INSTANCE_ID` from the state entry and `AWS_REGION` from the provider configuration. Run `aws sts get-caller-identity` to confirm the AWS identity. Run `aws ec2 describe-instances --instance-ids "$INSTANCE_ID" --region "$AWS_REGION" --query 'Reservations[].Instances[].[InstanceId,State.Name,VpcId,SubnetId]' --output table`. Compare the real response with state and configuration. Check other affected resource IDs in the corresponding AWS inventory. Keep errors as evidence; do not treat an access error or wrong region as proof that a resource is gone.

## Access needed
- Normal backend: `s3:ListBucket` for the relevant bucket path; `s3:GetObject` and `s3:PutObject` for the exact state object.
- Native locking: `s3:GetObject`, `s3:PutObject`, and `s3:DeleteObject` for the matching `.tflock` object. Normal backend operation does not require `s3:DeleteObject` on the state object.
- Historical inspection: `s3:ListBucketVersions` for listing versions and `s3:GetObjectVersion` for reading a specific version. Additional encryption-key permissions may be needed where applicable.
- Recovery-write approver and authorized access path: [record]. Restrict state contents and backup files as sensitive data.

## Decision exercise: interrupted apply
Hypothesis: a proposed older version lacks an EC2 address present in the current state. Before any write, compare the current and candidate inventories with the instance ID and actual AWS instance. If AWS still has that instance, do not treat the older snapshot as an infrastructure rollback: restoring state changes records, not AWS resources. Record the finding, preserve the current snapshot, and investigate the partial operation. This is a hypothetical decision exercise; fill actual results only after observing them.

## Approval and verification gate
- Proposed action, exact object version, alternatives, and reason: [record]
- Differences between configuration, both state versions, and live AWS: [record]
- Coordinator and approver: [record]
- Approved action or decision to make no state change: [record]
- After any separately authorized action, confirm `terraform state list` from both working copies.
- Review `terraform plan` against the live inventory before any apply. If useful, review `terraform plan -refresh-only` without applying it automatically.
- Final account, region, inventory, plan findings, evidence location, and permission to resume writes: [record].

Verified course plan date: 2026-11-01