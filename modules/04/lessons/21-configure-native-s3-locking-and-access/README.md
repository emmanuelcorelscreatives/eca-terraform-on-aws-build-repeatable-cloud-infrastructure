# 21. Configure Native S3 Locking and Access

[Course index](../../../../README.md)

## Learning objective

Configure use_lockfile=true and distinguish required state-object access from lock-file access.

## Materials

- [backend.tf.example](resources/01-backend.tf.example.txt) — Copyable application-root S3 backend example; substitute the dedicated bucket name and its region before use.
- [backend-access.json](resources/02-backend-access.json) — Copyable identity-policy example that separates bucket listing, state-object access, and lock-object access. Replace the example bucket and, if changed, every occurrence of the application key before attaching it to the approved backend-running identity.

## Clean-checkout exercise

Use the [offline state-custody workshop](../24-workshop-document-state-recovery/resources/02-Offline-state-custody-workshop.md) for this lesson. Original downloads above are live-track references, not commands to run in the fresh checkout.

## Check your understanding

Distinguish the default-workspace state key, lock key and backend access from provider access; no lock has been observed.

## Next lesson

Next, move the existing application state into that backend without changing resource ownership.

## Prerequisite and evidence boundary

Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: bucket-control contract and state/lock key inventory. See the [course-wide learner route](../../../../docs/learner-route.md).
