# Capstone teardown review — file-only track (L46–47)

Start with the [release target record](capstone-release.md). This is a review of fictional inventory cards, not an executable destroy artifact. No environment has been proved deployed, and no operation is authorized by a fixture.

## L46: stop on scope or ownership uncertainty

Tie the proposal to exact revision, reviewed input set, root, workspace, effective backend bucket/key/region, target account/provider region and effective identities. Compare deletion **addresses and remote IDs** to the pre-retirement inventory, owner and outside dependencies. Data lookups and removed output values are not resource deletions. Every deletion must be explained; totals are not sufficient. Review authorization separately from the existence of a plan file. A changed scope, inventory, inputs or stale review requires a new review. Keep real artifacts outside Git under approved custody.

**Worked stop:** the dev card lists its own instance but also the bootstrap bucket. Reject the whole proposal even if the count looks plausible. The bucket is independently owned and needed for both workload records. Preserve the redacted evidence and resolve ownership; do not edit a saved plan, target a subset as a workaround, change keys, bypass locking, or remove lifecycle guards.

## L47: close inventory, not just state

Expected order in an independently authorized real lab: review and retire dev while leaving backend access intact; reconcile dev retirement and verify staging's existing health; only then consider staging under its own reviewed evidence and approval. Stop on partial failure, stale evidence or staging health failure. Investigate dependencies and reconcile observed inventory before further destructive work; there is no generic undo.

Compare pre/post IDs directly, plus names/tags, known untagged objects and items created outside Terraform. Check instances, volumes, snapshots, IP allocations, VPC/subnet, network attachments, groups, routes and gateways; consider optional storage/logs and identity resources where the lab used them. An empty recorded address list is only one observation. Classify a remaining item as retained/shared, transient historical record, or unresolved leftover. Wrong-region or access-denied inventory is **unknown**, not absent. Assign owner and next action; no cleanup by label alone.

**Worked closeout:** a card shows empty dev managed addresses, an unattached dev volume, a terminated instance record and HTTP 503 for staging. Dev reconciliation is open; staging retirement is blocked. The volume needs an owner and separately reviewed disposition; the terminated entry is a historical record to verify, not a second deletion. Retain the backend and bootstrap record. Document custodian, cost rationale, retained version period and review date; eventual retirement is separate and must account for versions/delete markers. This card is not an observed AWS outcome.
