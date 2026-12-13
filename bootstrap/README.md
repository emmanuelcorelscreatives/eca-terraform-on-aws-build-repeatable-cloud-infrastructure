# Dedicated state bucket root

This independent root must not share state with either workload. Read [the reference guide](../docs/reference-lab.md) before any operation. The tracked `.tfvars.example` is documentation only, not a deployable identity or permission grant.

The bucket is versioned, AES256-encrypted, public access blocked and guarded by `prevent_destroy`; force deletion is not enabled. These declarations do not grant any user access. Backend IAM and recovery/retention require a separate reviewed decision. Keep bootstrap state and any recovery copies in approved protected storage, outside Git, including after workloads are retired. Do not remove lifecycle safeguards to make a teardown convenient.

No AWS operation or state migration is part of this delivery. Before any authorized future bootstrap, document the account, region, administrator, access roles, secure bootstrap-state custody, recovery approver and retained-version policy. Never enter their credentials in this repository. For local checks use only the disposable-copy mocked test described in the guide.

For a file-only introduction, use the [offline state-custody workshop](../modules/04/lessons/24-workshop-document-state-recovery/resources/02-Offline-state-custody-workshop.md). No Terraform invocation is needed for that track.
