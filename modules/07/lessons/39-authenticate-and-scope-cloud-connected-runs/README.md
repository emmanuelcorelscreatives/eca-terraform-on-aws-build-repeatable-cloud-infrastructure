# 39. Authenticate and Scope Cloud-Connected Runs

[Course index](../../../../README.md)

## Learning objective

Design a scoped authentication path for a trusted cloud-connected CI run.

## Materials

- [trust-policy.json](resources/01-trust-policy.json) — Illustrative exact-subject AWS role trust-policy draft; replace all example identifiers before use.
- [.github/workflows/ci-aws-identity.yml](resources/02-github-workflows-ci-aws-identity.yml) — Illustrative manual, main-branch-gated identity-check job; contains no Terraform deployment step.
- [ci-access-review.txt](resources/03-ci-access-review.txt) — Record the intended trust boundary, distinct environment scopes, and decisions for untrusted runs.

## Check your understanding

You can describe who should receive deployment access and which runs must not.

## Next lesson

Next, tie review to the exact commit, environment, inputs and plan that will be applied.

## Prerequisite and evidence boundary

Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: trusted workflow scope and proposed role boundary. See the [course-wide learner route](../../../../docs/learner-route.md).
