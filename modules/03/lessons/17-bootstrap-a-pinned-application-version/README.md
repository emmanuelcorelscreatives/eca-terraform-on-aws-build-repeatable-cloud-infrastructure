# 17. Bootstrap a Pinned Application Version

[Course index](../../../../README.md)

## Learning objective

Configure first-boot user data to install and start the integrity-checked, pinned application artifact.

## Materials

- [Example first-boot template](resources/01-Example-first-boot-template.txt) — A complete example for the supplied application's single-executable Linux artifact; the executable path and service arguments must match its documented runtime.
- [Terraform bootstrap wiring](resources/02-Terraform-bootstrap-wiring.txt) — Read the pinned manifest and render the template into the existing EC2 resource.
- [Bootstrap review commands](resources/03-Bootstrap-review-commands.txt) — Validate the configuration and review the exact saved plan before applying it.

## Check your understanding

The instance has instructions to start a verified, pinned version of the supplied application.

## Next lesson

Next, test the health response and diagnose a failure using evidence from each layer.

## Clean-checkout reference

Follow the reference template and vendored SHA-256 manifest to trace first boot; the original download illustrates a separate HTTPS artifact retrieval pattern. See the [reference lab guide](../../../../docs/reference-lab.md).

## Prerequisite and evidence boundary

Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: runtime definition and pinned release digest. See the [course-wide learner route](../../../../docs/learner-route.md).
