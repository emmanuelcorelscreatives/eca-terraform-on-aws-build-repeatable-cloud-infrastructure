# Lessons 43–48: Clean-checkout capstone handover, without AWS

Start at the top level of the exact reviewed local checkout. Read [release and target review](../../../../../docs/capstone-release.md), [cleanup and stop decisions](../../../../../docs/capstone-cleanup.md), and [the fictional case cards](../../../../../checks/fixtures/capstone-cards.json). No provider, installation, state, credentials, network, Terraform commands, or earlier working-copy data are needed. Use text inspection or, if already present, `python3 -B checks/capstone_review_checks.py` from the repository root. Expected: five file-only checks. The original downloads remain live-track references; do not run their commands in this exercise.

## Exercise and answer key

| Lesson | Task | Expected decision |
|---|---|---|
| 43 | Locate three dependency locks, distinct declarations, artifact manifest, bootstrap controls and exclusions. | Record paths; declarations and tracked bytes are not runtime observations. |
| 44 | Compare dev/staging target records and pinned digests, then inspect the wrong-version HTTP 200 card. | Do not promote. The target and release must both match. An empty directory cannot attest to target ownership. |
| 45 | Review the `LabNote` change, outside value and failed promotion. | Keep staging unchanged; reject unexplained actions. Revert or adopt only with approved configuration and fresh evidence; a release rollback is a new reviewed change, not a state restore. |
| 46 | Match each deletion entry with the dev inventory and owner. | Reject the cross-root bootstrap deletion; summary counts do not approve deletions. |
| 47 | Reconcile dev inventory, staging health and backend retention. | Open the dev volume issue, halt staging retirement, and retain the separately managed bucket. |
| 48 | Hand the evidence index below to a peer and have them locate the paths and explain the stop decisions. | Paper review only; record ambiguous steps, correction owner, and retest. Do not claim a live capstone pass. |

## Evidence index and handover gates

For every claim capture **revision | environment and target reference | date | expected result | observed result | protected record reference | reviewer | decision/open owner**. Use synthetic labels only for this worksheet. A peer should find the correct root, default key, approved artifact digest and health rule without guessing; identify who approves a new release or cleanup; explain the bootstrap custody boundary; and be able to find the evidence without relying on an absolute path on the previous operator's machine.

| Evidence group | File-only evidence available | Live status |
|---|---|---|
| Repository layout, targets and artifact | Tracked declarations, manifest digest and fixture checks | Target ownership, effective identity, apply, health and normal no-change: not exercised |
| State, address migration and recovery | Custody workshop and address examples; no state migration asserted for a clean target | Actual same-state moves, lock conflict, backups and recovery: not exercised |
| Change, promotion and drift | Expected decisions from cards | Actual plans, change, drift reconciliation and stable results: not exercised |
| Teardown and retained backend | Fictional review/leftovers; a retention decision template | Execution, reconciled inventory and named live custodian: not exercised |

Retain the saved rubric: configuration/reuse 25, application environment 20, state/separation 25, review/troubleshooting 15, repeatability/cleanup 15; suggested 70/100 for the **full** project. Do not award live points for these cards. Exposed credentials/state, shared environment state, unexplained deletions and missing cleanup evidence are blockers regardless of score. If the lab was never deployed, mark deployment and retirement as not exercised rather than saying “retired.” If an earlier lab was deployed, use its distinct protected records, not this checkout as proof. Hand over open actions with an owner, evidence needed and next review date.
