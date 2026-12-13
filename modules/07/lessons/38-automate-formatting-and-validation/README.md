# 38. Automate Formatting and Validation

[Course index](../../../../README.md)

## Learning objective

Create a minimal CI workflow that checks formatting and validates Terraform configuration.

## Materials

- [.github/workflows/terraform-checks.yml](resources/01-github-workflows-terraform-checks.yml) — Complete minimal GitHub Actions workflow for formatting and validating the development and staging Terraform roots. Set terraform_version to the version supported by the repository before using it.

## Check your understanding

Routine syntax and formatting checks can run automatically without claiming to verify deployment.

## Next lesson

Next, consider how a cloud-connected run would authenticate without exposing broad credentials.

## Clean-checkout reference

The reference includes a PR-only validation workflow and a reproducible local mock lane. Use the tracked workflow as a unit rather than copying a lesson snapshot over it. See the [reference lab guide](../../../../docs/reference-lab.md).

## Prerequisite and evidence boundary

Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: pinned roots, lock files and no-backend check instructions. See the [course-wide learner route](../../../../docs/learner-route.md).
