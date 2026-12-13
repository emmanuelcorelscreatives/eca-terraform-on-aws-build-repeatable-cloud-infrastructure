# Reference lab: validation and handover

This is a **clean-checkout reference**, not an upgrade to infrastructure from an earlier lesson. It occupies the final repository paths used by lessons 25–30 and 43–48. Do not point it at an earlier state's key or add its files to an existing stateful root without an explicit address-and-state migration review. This reference intentionally does not supply a generic `moved` block or active import: both require the real source addresses and intended ownership. Worksheets and download examples are snapshots, not files to layer indiscriminately onto these roots.

## Setup and checks without AWS

Use Terraform 1.14.6 (the tested version; configuration requires at least that version and less than 2.0), Python 3 and Bash. AWS provider 6.0.0 is pinned for repeatability, not a recommendation to skip future provider/security review. Before working offline, provision the verified provider package for your platform in a local filesystem mirror. Configure Terraform to use only that mirror, with no `direct` method; use a clean home, no AWS environment variables or credentials, no backend or cloud, and network isolation where available (only loopback is needed for the Python checks). For the initial dependency acquisition only, the public provider distribution service may be used; it is not an AWS deployment or state service.

From the repository root, with your `TF_CLI_CONFIG_FILE` pointing to the filesystem-mirror config:

```bash
terraform fmt -check -recursive
for root in bootstrap envs/dev envs/staging; do
  terraform -chdir="$root" init -backend=false -input=false -lockfile=readonly
  terraform -chdir="$root" validate -no-color
done
terraform -chdir=bootstrap test -no-color
# The module is not a deployment root. For tests, stage a temporary independent copy.
scratch=$(mktemp -d)
cp -R modules/app_environment "$scratch/"
cp envs/dev/.terraform.lock.hcl "$scratch/app_environment/"
terraform -chdir="$scratch/app_environment" init -backend=false -input=false -lockfile=readonly
terraform -chdir="$scratch/app_environment" test -no-color
python3 -B checks/release_checks.py
python3 -B checks/course_contract.py
```

Use a fresh disposable checkout for these commands, never an initialized checkout with real state. The repository's tests use `mock_provider` and `command = plan`: no real state or AWS API is needed. Expected: format and all three root validations exit 0; one bootstrap and six module cases pass; Python checks versions `1.0.0` and `1.1.0` in both environments (HTTP 200 on `/health`, 404 on an unknown path, correct version/environment JSON). `bash -n` checks the four rendered scripts without running them. The PR workflow checks structure and the local health fixture; its provider install may download a public package. It does **not** configure a cloud identity, plan against AWS, apply or run the mocked tests.

For lessons 20–24, start with the [file-only state-custody workshop](../modules/04/lessons/24-workshop-document-state-recovery/resources/02-Offline-state-custody-workshop.md). It does not require Terraform or the provider mirror.

For lessons 43–48, use the [file-only release and capstone track](capstone-release.md) and [teardown review](capstone-cleanup.md). A new checkout does not reset or authorize any earlier lab target.

### Practice and answer key

| Exercise | Expected observation / solution |
|---|---|
| Trace the public path (13–18) | Dev `10.42.1.0/24` is derived from `10.42.0.0/16`; staging uses `10.43.1.0/24`. The instance has a public IPv4, a subnet route to the attached IGW, and TCP 3000 ingress from the supplied `/32` only. There is no inbound SSH. Root storage is encrypted and IMDSv2 is required. |
| Explain the backend boundary (19–24) | The bootstrap bucket is versioned, uses SSE-S3, blocks public access, and has `prevent_destroy` plus no force deletion. Dev and staging have different object keys and `.tflock` objects. The AWS provider account guard is not a backend IAM restriction. |
| Review changes (25–36) | In the mock cases, world ingress, `latest`, and a noncanonical VPC fail. A release pin changes the rendered user data and is configured to replace the EC2 instance. Mock fresh-plan tests do not establish a real replacement diff or confirm drift; inspect a reviewed live plan only in a separately authorized lab. |
| Promote and verify (37–45) | In the solution, only the calling root selects `app_version`. Test `1.1.0` in dev before selecting it in staging; compare each environment's `status`, `environment` and `version`, not just HTTP 200. The service version is in the decoded executable, not inferred from an EC2 tag. |
| Handover and teardown (46–48) | Record commit, root, reviewed plan identity, authorized account/region, health results, and remaining resources separately. Retire workload roots before considering the backend; the bucket and its versions are retained pending separate approval. |

## Cloud boundary — not exercised here

The live course labs require a separately authorized isolated AWS account, approved spending and identity, a known commercial region, a region-specific pinned Amazon Linux 2023 AMI with `/usr/bin/python3`, cloud-init, SSM Agent, expected system utilities, and compatible instance type. Do not use the documentation-only input examples as real values. No dependencies or application bytes are fetched at boot: the reference takes the lesson's single-executable artifact pattern and vendors a small Python health service as a self-contained substitute for the upstream Node inspection example. The digest is checked both before provisioning and during bootstrap; changes to the tracked artifact and digest still require Git review. The lab intentionally uses one public virtual machine per environment, plain HTTP restricted to one approved client, no production data, and no HA. EC2, public IPv4, S3 versions, and related usage can incur charges.

- `bootstrap/` is independent; keep its local state and backups in approved encrypted custody. The retained bucket is not workload-managed.
- `envs/dev/` and `envs/staging/` use separate keys. In each private `config.s3.tfbackend`, set the actual independently verified bucket and Region only; keep the committed key and `use_lockfile` rather than overriding them. Use a separately authorized backend identity scoped to the correct account, bucket and key. Grant narrowly scoped bucket listing, Get/Put for the environment's state object, and Get/Put/Delete for its `.tflock` object. Do not grant routine deletion of the state object. Confirm ownership, access, and version controls before any backend initialization; the provider's account allowlist does not apply to backend access. Never place credentials in Terraform inputs, backend config or Git.
- A first boot can fail after EC2 reports running. Use authorized SSM to inspect cloud-init and the non-root `lab-app` unit; check the service locally first, then from the approved source IP. A changed release can replace the instance and change its public IP, with a period of downtime.
- Before live plan review, verify the checkout, root, allowed account, region, role, effective backend key and configuration; retain approved evidence without exporting sensitive state or plans. A plan can disclose private values even when a CLI shows them as sensitive. A no-change claim requires a fresh normal plan with `-detailed-exitcode` (0 = no diff, 2 = diff, 1 = error); a successful apply/exit alone is not a health result.
- For genuine drift, compare a refresh-only review with a normal plan before deciding to revert the drift or adopt it in tracked configuration. For import, only use a supplied authorized bucket that isn't tracked by another state and isn't the backend bucket. Worksheet placeholders are deliberate and must not be used as real identities. Never run force-unlock, raw state edits, import, migration or destroy based on mock results.

Historical download examples differ on directory names, CIDRs, labels and artifact delivery. The aligned lesson 30 downloads explain the optional `LabNote` tag exercise and its mock-only evidence boundary. For the clean-checkout track use the paths and values above, and do not replace working source with a worksheet fragment. Remote state, locking, first boot on EC2, regional availability, IAM behavior, drift/import/recovery and destruction remain live-lab outcomes rather than locally verified facts.
