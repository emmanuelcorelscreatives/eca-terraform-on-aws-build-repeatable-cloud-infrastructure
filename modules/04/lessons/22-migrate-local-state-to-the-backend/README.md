# 22. Migrate Local State to the Backend

[Course index](../../../../README.md)

## Learning objective

Migrate the application root's local state and verify the backend object and managed-resource inventory.

## Materials

- [Application state migration record](resources/01-Application-state-migration-record.txt) — Record the migration destination and the two post-migration checks without copying sensitive state contents.

## Clean-checkout exercise

Use the [offline state-custody workshop](../24-workshop-document-state-recovery/resources/02-Offline-state-custody-workshop.md) for this lesson. Original downloads above are live-track references, not commands to run in the fresh checkout.

## Check your understanding

Explain the two verification gates and why a fresh checkout is not a migration source; no migration was performed.

## Next lesson

Next, use a second working copy to observe what locking does during concurrent work.

## Prerequisite and evidence boundary

Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: custody/backup decision and known source/destination ownership. See the [course-wide learner route](../../../../docs/learner-route.md).
