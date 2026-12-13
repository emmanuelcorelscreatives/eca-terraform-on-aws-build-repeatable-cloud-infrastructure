# Capstone release review — file-only track (L43–45)

## Start in the right track

Use a clean local checkout of the reviewed reference revision. Record the commit; use only Git and a text reader (optional existing Python 3). Do not copy `.terraform`, local variables, backend metadata, state, credentials or saved plans from any working copy. Do not initialize, deploy, or contact a service. The original handouts describe a separately authorized live track; their commands are not part of this workshop.

**A fresh directory is not a fresh target.** An earlier lab—even in the same approved account—has its own resources, ownership and effective destination. Do not point this reference at that state, plug an earlier bucket/key into the samples, or choose a different key to create another owner of existing objects. If target isolation and ownership are not independently established, stop. A separately authorized continuation of a known deployed lab is an existing-state review, not the fresh-target exercise. Do not add migration blocks to make it look fresh.

## L43: audit the tracked contract

| Question | Expected file observation |
|---|---|
| Who owns the backend controls? | `bootstrap/` is independent, with its own lock file and no configured backend. Read the [custody workshop](../modules/04/lessons/24-workshop-document-state-recovery/resources/02-Offline-state-custody-workshop.md). |
| What differs between workload roots? | Both call `modules/app_environment/`; `envs/dev` declares `envs/dev/terraform.tfstate` and `10.42.0.0/16`; `envs/staging` declares `envs/staging/terraform.tfstate` and `10.43.0.0/16`. These are default-workspace declarations, not proof of effective selection. Both declare `use_lockfile = true` and have their own tracked provider locks. |
| What may be committed? | Source, docs, examples and locks. Review Git's tracked paths as well as `.gitignore`; ignore rules do not protect already-tracked files. Do not inspect or expose private contents. |
| What can you conclude about controls? | The source declares a restricted client `/32`, no inbound SSH, an instance profile, encrypted root storage, and IMDSv2. The PR workflow declares formatting/schema validation; reading it is not a hosted CI result. |

Record `path → observation → limitation → owner of missing evidence`. Example: a dependency lock file pins provider package selection; it neither supplies AWS access nor verifies the installed runtime. Terraform 1.14.6 and AWS provider 6.0.0 are the reference's tested CLI and provider, not needed for this file-only exercise. Any future live review must independently verify authorized identities, cost approval, approved `/32`, compatible regional AL2023 AMI, tool versions and required runtime (including Python 3 and SSM Agent). Do not promote the example IDs to live inputs.

## L44: bind target, artifact and result

From each root trace `app_version` to `modules/app_environment/releases/manifest.json`, the exact vendored executable, and `app.sh.tftpl`. The selected file digest is checked before boot configuration is accepted and again by the bootstrap script; neither check proves a successful boot. No moving or external application URL is required. The example starts at `1.0.0`; the promotion card uses `1.1.0`. Same version across environments is fine; sharing a target state or accepting the wrong environment is not.

For a hypothetical release approval bind **revision, root/workspace, backend bucket/key/region and effective backend identity, target account/provider region and effective provider identity, input reference, release and digest, protected plan reference and reviewer**. Backend and provider boundaries are independent. A new revision, input, state or target invalidates the previous review; do not reuse development approval for staging. Target labels in the exercise are fictional; there are no usable accounts, endpoints or plans.

Expected health evidence for each environment: endpoint derived from that root's `health_url`, checked from its approved client, HTTP 200 and JSON `status=ok`, matching `environment` and exact `version`. Keep the output `instance_id` as a protected inventory reference, not as proof of health. Confirm distinct targets; redact endpoint and identity data before sharing. A separate fresh normal detailed plan after any approved change would need exit **0** for no change; **1** means error and **2** means a proposed diff. Neither a successful HTTP response nor exit 0 proves the other. Here all live columns are **not exercised**.

## L45: review change, drift and rollback

Use the existing `lab_note` exercise, not the original handout's `extra_tags.change_marker` VPC edit: the reference has no `extra_tags` input. A development-only `baseline → dev-trial` targets the **EC2 `LabNote`**; the VPC tag set and application release are not the target. Expect a tag-only in-place proposal and a separately verified staging no-change result in a real review; file comparisons do not establish either. Stop on staging differences, replacement, unexpected actions or a nonclean baseline. Record configured value, last recorded value and outside value separately. A hypothetical change to that same managed key can be reverted by keeping approved configuration and reviewing reconciliation, or adopted by changing the reviewed configuration to an allowed value. No outside edit is part of this exercise; unrelated changes are not test drift.

**Worked stop/rollback case:** Development expects `1.1.0`; a hypothetical HTTP 200 says `dev`, `1.0.0`. Stop promotion, preserve the redacted result, verify endpoint/instance association and investigate bootstrap before assuming the artifact failed. If the reviewer chooses artifact rollback, select the previously verified `1.0.0` bytes by digest as a new development change. Require a new review for probable EC2 replacement, downtime and a changed IP (`user_data_replace_on_change = true`); do not reuse an old plan, restore old state or treat this as undoing AWS actions. A forward fix follows the same target and approval gates. Recheck development health/version and no-change independently before reconsidering promotion; staging remains untouched. No boot or rollback was executed here.
