# Lessons 20–24: State custody without a backend

This supplement uses printed or JSON scenario cards in the **fresh reference checkout**, not the deployment followed in the recordings. Keep the original handouts for the separately authorized live track. Do not run their commands here. There is no state file, IAM policy to attach, backend session, account, cloud resource or simulated successful deployment in this exercise.

## Setup and evidence

Start with the repository top level in a clean local checkout. Read `bootstrap/{main.tf,versions.tf,README.md,terraform.tfvars.example}`, the two `envs/*/backend.tf` files and `checks/fixtures/custody-cards.json`. Open files as text; do not copy the example inputs, install anything, initialize Terraform, set credentials, or make a console/CLI request. Python 3, if already available, runs the optional **file-only** check: `python3 -B checks/state_custody_checks.py`. Without Python, complete the same worksheet by inspection. Expected checker result: four passing tests. Nothing in the cards is a real or Terraform-readable state snapshot.

Keep a worksheet with separate **file/card observation**, **expected live behavior**, and **live evidence** columns. Mark live evidence “not exercised” throughout. The earlier state-boundary lesson explains why a lost record is not resource deletion; there is no need to open any real state for this follow-on.

## 20 — Bootstrap and custody

Exercise: identify the owner of the bucket controls, where the bootstrap record would live, and what remains at workload retirement. Name hypothetical custodian, retriever and restore approver roles; do not enter personal or lab identities.

Solution: `bootstrap/` has no configured backend and is independent of both workloads. The reference differs from the handout: it takes an explicit sandbox account input with a provider account guard, not a caller-identity name lookup, and explicitly disables force deletion. Find versioning `Enabled`, `AES256`, all four public-access flags, and `prevent_destroy`. Guardrails are declarations, not evidence of settings on a bucket or IAM access; removing the guarded declaration removes that lifecycle protection. Retain bootstrap state and versions under separate protected custody and an approved retention decision. Keep working files, backups, and plans out of Git; keep provider locks tracked. Next: identify the application backend identity and its object permissions, not the EC2 instance role.

## 21 — Native locks and scoped access

Exercise: for the dev **default-workspace declaration**, write the tuple root, workspace, bucket label, backend region label, state key, lock key; compare with staging. Mark which permission needs a bucket resource and which needs an exact object resource.

Solution: `envs/dev/terraform.tfstate` and `envs/staging/terraform.tfstate` are different from the historical `application/terraform.tfstate` example. Append `.tflock` to each full key. Both roots declare `use_lockfile = true`; the pinned compatible Terraform CLI provides that feature, not the AWS provider or DynamoDB. The private backend input would supply bucket and backend region, not credentials. Provider region and provider authentication are separate, and the provider account allowlist does not guard backend access. For this single-key exercise, use scoped bucket listing; state Get/Put; lock Get/Put/Delete. No routine state Delete. Recovery version listing/read are separate review items; this matrix is conceptual, not a deployable policy or proof effective IAM permissions work. Next: distinguish the existing ownership record from the empty fresh checkout.

## 22 — Migration decision (paper only)

Exercise: use the cards to name the hypothetical source owner, exact destination and expected managed bindings. Decide what to do if the destination is occupied, the source is missing, or a metadata check succeeds but a binding is missing. Identify two distinct verification records.

Solution: migration requires the **earlier existing application root and its own nonempty record**, a protected and access-restricted backup kept outside Git, known destination ownership, and a coordinated pause of writers. The card marks the destination unused only in its fictional scenario. Stop on an unknown or occupied target, missing source, wrong tuple or undocumented writer; never select a spare key to proceed. A fresh checkout has nothing to migrate; neither bootstrap state nor local backend metadata is application state. Migration copies the ownership record; reconfiguration alone does not copy it; ordinary Terraform variables cannot pick the backend. Expected verification is (1) metadata for the exact destination object and (2) all intended managed bindings accounted for from the correct root, without treating lookup addresses as ownership. Neither alone establishes live resource health. Retain the protected backup, not a second writable copy. Next: compare two working-copy identities before considering concurrency.

## 23 — Second collaborator (sequence cards only)

Exercise: arrange the four collaboration cards; challenge the result by substituting the staging key or a nondefault workspace in copy B. What changes if the lock owner is unknown or the timestamp is old?

Solution: compare committed revision, CLI/provider selections, effective bucket/key/region, workspace, intended backend identity, inputs and managed inventory first. Separate checkouts can share a backend tuple without sharing uncommitted configuration or copying state/secrets. A holds the lock, B should be blocked in a real matching test, A exits normally, then B can retry after confirming release. A different key or workspace invalidates the collision comparison. A timestamp alone proves neither abandonment nor ownership; pause and investigate, never disable locking or delete the lock object to continue. The card sequence is observed text only: no collision or release was actually observed. A successful retry would not itself approve an infrastructure change. Next: record how recovery decisions get approved.

## 24 — Recovery decision and handover

Exercise: build a three-way comparison of configuration/expected bindings, current and candidate records, and provided inventory. Identify who pauses writers (including automation), keeps a protected current backup, inspects the exact historical version without making it current, and approves any recovery write separately. Consider an access-denied inventory result.

Solution: `card-old` lacks `module.app_environment.aws_instance.app`, while `card-current` binds it to `fixture-instance-A`, which is present on the hypothetical inventory card. **Do not restore the candidate**; investigate the interruption and preserve the current record. Version age is not evidence of correctness. State restoration would change ownership records, not roll infrastructure back. Access denied or wrong region is unknown, not absent. In a separately authorized real runbook, distinguish scoped historical list/read permissions from recovery write approval, record exact version/object identity and compare both working copies and live inventory before resuming writes. Keep state and identifiers under approved custody; use evidence references rather than snapshot contents. No recovery write or live read was attempted for this exercise. Carry the known inventory and boundary decision to lesson 25; do not turn a fresh reference checkout into an earlier deployment by adding a key or an address mapping.
