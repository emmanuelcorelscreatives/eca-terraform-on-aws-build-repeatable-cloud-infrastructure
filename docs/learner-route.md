# Saved-source fit and learner route

All 48 objectives and next-step sections were compared with the saved course plan. This route is not evidence that the live objectives were completed. The source recording varies paths at lessons 25–30; the explicit download adaptation and reference contract select one fresh-checkout interface instead of silently renaming the recorded course.

Start with [the reference guide](reference-lab.md). Never use this reference as an upgrade to a deployed earlier lesson. Live state recovery, drift, import and retirement are deliberately not simulated into success.

## Highest-impact repair: lessons 25–30

The downloads now agree on `modules/app_environment`, `module.app_environment`, derived subnets and `envs/{dev,staging}/terraform.tfstate`. The `lab_note` input restores the original development-only tag exercise without touching the application release or staging inputs. The snapshot recording uses other example names; the adapted downloads say so. No automatic state migration is supplied.

The mock suite checks independently selected inputs; it does not read actual state or prove live staging independence. Backend config comparison is also not a lock-conflict test. Students needing the original live outcomes must use a separately authorized lab and actual observations.

## Course-wide prerequisite and next-step review

### 1. Course Introduction and Landing-Page Video
- Saved objective: Describe the final repository and demonstrate the development-to-staging workflow learners will build.
- Entry prerequisite / boundary: Local tool/identity and bounded-cost preparation; no provisioning required for offline review. Bring: course orientation.
- Next step: Next, connect that workflow to Terraform configuration, state and real AWS resources.
- Review classification: Objective and next step retained; live completion not inferred.

### 2. Infrastructure as Code and the Terraform Workflow
- Saved objective: Explain how Terraform configuration, provider APIs, real resources and state relate across the core CLI workflow.
- Entry prerequisite / boundary: Local tool/identity and bounded-cost preparation; no provisioning required for offline review. Bring: course scope and one worked example.
- Next step: Next, inspect the supplied application to see what that infrastructure must support.
- Review classification: Objective and next step retained; live completion not inferred.

### 3. Inspect the Supplied Application and Lab Design
- Saved objective: Identify the supplied application's runtime requirements and map them to the core EC2 lab environment.
- Entry prerequisite / boundary: Local tool/identity and bounded-cost preparation; no provisioning required for offline review. Bring: application manifest, entrypoint and health contract.
- Next step: Next, confirm that your AWS identity and spending controls are ready before creating resources.
- Review classification: Objective and next step retained; live completion not inferred.

### 4. Prepare AWS Identity and Spending Controls
- Saved objective: Verify the authorized AWS identity and target region and produce a bounded lab cost estimate.
- Entry prerequisite / boundary: Local tool/identity and bounded-cost preparation; no provisioning required for offline review. Bring: planned resource list and an authorized-lab budget worksheet.
- Next step: Next, verify the local tools and establish a repository that keeps sensitive files out of Git.
- Review classification: Objective and next step retained; live completion not inferred.

### 5. Install the Tools and Start the Repository
- Saved objective: Create a Git repository with verified tools, version constraints, a committed dependency lock file and safe exclusions.
- Entry prerequisite / boundary: Local tool/identity and bounded-cost preparation; no provisioning required for offline review. Bring: verified binary and a clean Git checkout.
- Next step: Next, put the account, region, cost and cleanup checks together in a lab-readiness workshop.
- Review classification: Objective and next step retained; live completion not inferred.

### 6. Workshop: Prove Lab Readiness
- Saved objective: Produce a readiness record that identifies the authorized account, region, access path, anticipated resources and cleanup order.
- Entry prerequisite / boundary: Local tool/identity and bounded-cost preparation; no provisioning required for offline review. Bring: tool, access, budget and cleanup checklist.
- Next step: Next, configure the AWS provider and begin writing Terraform that can be reviewed before it changes anything.
- Review classification: Objective and next step retained; live completion not inferred.

### 7. Configure the AWS Provider and Read the Schema
- Saved objective: Configure the constrained AWS provider and identify documented resource arguments and computed attributes.
- Entry prerequisite / boundary: Earlier readiness record and basic typed HCL; real resource/lookup/apply outcomes require an authorized lab. Bring: pinned provider and local mirror.
- Next step: Next, declare a small resource and see how its Terraform address relates to its AWS identifier.
- Review classification: Objective and next step retained; live completion not inferred.

### 8. Declare Resources and Inspect Their Addresses
- Saved objective: Create a tagged lab resource and identify its configuration address and remote identifier.
- Entry prerequisite / boundary: Earlier readiness record and basic typed HCL; real resource/lookup/apply outcomes require an authorized lab. Bring: resource declaration and address notation.
- Next step: Next, make the configuration easier to adapt with validated inputs and derived values.
- Review classification: Objective and next step retained; live completion not inferred.

### 9. Use Variables, Locals and Validation
- Saved objective: Define typed, documented and validated inputs and derive consistent names and tags with locals.
- Entry prerequisite / boundary: Earlier readiness record and basic typed HCL; real resource/lookup/apply outcomes require an authorized lab. Bring: known input values and naming rules.
- Next step: Next, read existing AWS information without taking ownership of it and expose useful results.
- Review classification: Objective and next step retained; live completion not inferred.

### 10. Read Data Sources and Export Outputs
- Saved objective: Add a data lookup and outputs while explaining the ownership and state implications of each.
- Entry prerequisite / boundary: Earlier readiness record and basic typed HCL; real resource/lookup/apply outcomes require an authorized lab. Bring: resource versus data-source distinction.
- Next step: Next, model ordering through references and choose resource-instance keys that remain stable.
- Review classification: Objective and next step retained; live completion not inferred.

### 11. Model Dependencies and Stable Resource Instances
- Saved objective: Explain resource ordering through references and select stable instance keys for repeated resources.
- Entry prerequisite / boundary: Earlier readiness record and basic typed HCL; real resource/lookup/apply outcomes require an authorized lab. Bring: resource references and candidate stable keys.
- Next step: Next, use these building blocks in a complete saved-plan review and apply.
- Review classification: Objective and next step retained; live completion not inferred.

### 12. Workshop: Review and Apply a Saved Plan
- Saved objective: Apply a reviewed saved plan and demonstrate an expected update, a validation failure and a final no-change plan.
- Entry prerequisite / boundary: Earlier readiness record and basic typed HCL; real resource/lookup/apply outcomes require an authorized lab. Bring: sample change and failure criteria.
- Next step: Next, start the application environment by creating its own VPC and subnet.
- Review classification: Objective and next step retained; live completion not inferred.

### 13. Build an Environment-Specific VPC and Subnet
- Saved objective: Provision a tagged VPC and subnet with explicit CIDRs suitable for one lab environment.
- Entry prerequisite / boundary: Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: VPC/subnet CIDR worksheet.
- Next step: Next, give that subnet the routing needed for the lab's internet-connected runtime.
- Review classification: Objective and next step retained; live completion not inferred.

### 14. Add Routes and Internet Connectivity
- Saved objective: Connect the lab subnet to an internet gateway through a route table and trace its traffic paths.
- Entry prerequisite / boundary: Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: VPC/subnet design.
- Next step: Next, narrow that access to the approved application client range.
- Review classification: Objective and next step retained; live completion not inferred.

### 15. Restrict Access with Security Groups
- Saved objective: Configure application ingress from an approved source CIDR, no inbound SSH and the egress required by the lab.
- Entry prerequisite / boundary: Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: intended route and approved client scope.
- Next step: Next, provision the EC2 runtime and give it a separate, scoped management identity.
- Review classification: Objective and next step retained; live completion not inferred.

### 16. Provision the EC2 Runtime and Identity
- Saved objective: Provision the documented EC2 runtime with encrypted root storage, IMDSv2 and an appropriate instance profile.
- Entry prerequisite / boundary: Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: network path and AMI/runtime requirements.
- Next step: Next, use the supplied bootstrap template to start a specific application version.
- Review classification: Objective and next step retained; live completion not inferred.

### 17. Bootstrap a Pinned Application Version
- Saved objective: Configure first-boot user data to install and start the integrity-checked, pinned application artifact.
- Entry prerequisite / boundary: Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: runtime definition and pinned release digest.
- Next step: Next, test the health response and diagnose a failure using evidence from each layer.
- Review classification: Objective and next step retained; live completion not inferred.

### 18. Workshop: Verify and Troubleshoot the Deployment
- Saved objective: Verify application health from the approved client and diagnose and correct a seeded deployment failure.
- Entry prerequisite / boundary: Provider/resource basics and known app contract; reference supports static/mock controls, not EC2 or remote health. Bring: expected health body and layer-by-layer diagnostic checklist.
- Next step: Next, examine the state that records this deployment and why it needs protection.
- Review classification: Objective and next step retained; live completion not inferred.

### 19. Understand State and Its Security Boundary
- Saved objective: Inspect state metadata and resource addresses and explain the operational consequences of exposing or losing state.
- Entry prerequisite / boundary: Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: resource-address inventory or a paper example.
- Next step: Next, create an independently managed place to store that state.
- Review classification: Objective and next step retained; live completion not inferred.

### 20. Bootstrap the S3 Backend Separately
- Saved objective: Create a dedicated S3 state bucket from an independent bootstrap root with documented controls and bootstrap-state retention.
- Entry prerequisite / boundary: Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: separate bootstrap boundary and retention decision.
- Next step: Next, configure native S3 locking and the access needed for state and lock files.
- Review classification: Objective and next step retained; live completion not inferred.

### 21. Configure Native S3 Locking and Access
- Saved objective: Configure use_lockfile=true and distinguish required state-object access from lock-file access.
- Entry prerequisite / boundary: Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: bucket-control contract and state/lock key inventory.
- Next step: Next, move the existing application state into that backend without changing resource ownership.
- Review classification: Objective and next step retained; live completion not inferred.

### 22. Migrate Local State to the Backend
- Saved objective: Migrate the application root's local state and verify the backend object and managed-resource inventory.
- Entry prerequisite / boundary: Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: custody/backup decision and known source/destination ownership.
- Next step: Next, use a second working copy to observe what locking does during concurrent work.
- Review classification: Objective and next step retained; live completion not inferred.

### 23. Simulate a Second Collaborator
- Saved objective: Reproduce a controlled state-lock conflict between working copies and identify the safe response.
- Entry prerequisite / boundary: Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: approved isolated collaboration scenario or paper walkthrough.
- Next step: Next, turn state-version and lock incidents into a careful recovery procedure.
- Review classification: Objective and next step retained; live completion not inferred.

### 24. Workshop: Document State Recovery
- Saved objective: Produce a state access and recovery runbook that reconciles a proposed recovery with live resources.
- Entry prerequisite / boundary: Existing authorized inventory and protected recovery custody for live exercises; never use fake state to imply recovery. Bring: version recovery decision and stop conditions.
- Next step: Next, extract the working application stack into a module that both environments can use.
- Review classification: Objective and next step retained; live completion not inferred.

### 25. Extract a Focused Application Module
- Saved objective: Organize the existing network and application resources into one focused child module.
- Entry prerequisite / boundary: Known track and interface; corrected offline cluster links module/root choices and teaching tag without changing live ownership. Bring: single-root inventory or fresh reference files.
- Next step: Next, define the module inputs and outputs each environment will use.
- Review classification: Offline reference adaptation; source recording differs.

### 26. Design the Module Interface
- Saved objective: Define documented, typed module inputs and return only useful resource and endpoint outputs.
- Entry prerequisite / boundary: Known track and interface; corrected offline cluster links module/root choices and teaching tag without changing live ownership. Bring: extracted module and caller boundary.
- Next step: Next, preserve the existing resources as their Terraform addresses move into the module.
- Review classification: Offline reference adaptation; source recording differs.

### 27. Refactor Without Recreating Resources
- Saved objective: Use supported moved blocks to preserve resource ownership through the module refactor.
- Entry prerequisite / boundary: Known track and interface; corrected offline cluster links module/root choices and teaching tag without changing live ownership. Bring: equivalent definitions and known old/new addresses or paper fixture.
- Next step: Next, create distinct roots that call this one module.
- Review classification: Offline reference adaptation; source recording differs.

### 28. Create Separate Environment Roots
- Saved objective: Configure envs/dev and envs/staging with distinct backend keys, inputs, names and network CIDRs.
- Entry prerequisite / boundary: Known track and interface; corrected offline cluster links module/root choices and teaching tag without changing live ownership. Bring: reviewed module interface and root/key mapping.
- Next step: Next, compare this approach with CLI workspaces and the stronger boundaries some organizations need.
- Review classification: Offline reference adaptation; source recording differs.

### 29. Understand Workspaces and Real Isolation
- Saved objective: Compare CLI workspaces with separate roots and identify when state separation is insufficient isolation.
- Entry prerequisite / boundary: Known track and interface; corrected offline cluster links module/root choices and teaching tag without changing live ownership. Bring: both root layouts and declared default keys.
- Next step: Next, deploy both roots and test that a development-only change does not affect staging.
- Review classification: Offline reference adaptation; source recording differs.

### 30. Workshop: Deploy Both Environments
- Saved objective: Deploy both roots through the shared module and prove a development-only input change leaves staging unchanged.
- Entry prerequisite / boundary: Known track and interface; corrected offline cluster links module/root choices and teaching tag without changing live ownership. Bring: root comparison plus pinned mirror and mock fixture.
- Next step: Next, learn to investigate plan decisions before accepting a replacement or other surprising change.
- Review classification: Offline reference adaptation; source recording differs.

### 31. Read Replacement and Lifecycle Decisions
- Saved objective: Identify the cause and impact of a proposed replacement and assess relevant lifecycle options.
- Entry prerequisite / boundary: Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: known baseline and change intent.
- Next step: Next, make a harmless out-of-band change so you can see drift in a refreshed plan.
- Review classification: Objective and next step retained; live completion not inferred.

### 32. Detect a Controlled Out-of-Band Change
- Saved objective: Detect a console-made lab tag change and compare configuration, state and the actual AWS value.
- Entry prerequisite / boundary: Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: applicable tag baseline and rollback decision.
- Next step: Next, choose deliberately whether Terraform should reverse that change or retain it.
- Review classification: Objective and next step retained; live completion not inferred.

### 33. Choose Whether to Revert or Adopt Drift
- Saved objective: Reconcile controlled tag drift through a documented revert or adopt decision and verify a stable plan.
- Entry prerequisite / boundary: Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: recorded before/after tag evidence or case study.
- Next step: Next, bring a supplied, previously unmanaged lab object under clear Terraform ownership.
- Review classification: Objective and next step retained; live completion not inferred.

### 34. Import an Existing Lab Resource
- Saved objective: Import a supplied unmanaged lab resource using matching configuration and a supported declarative import block.
- Entry prerequisite / boundary: Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: unmanaged authorized target with explicit ownership check or paper worksheet.
- Next step: Next, examine what to do when an apply stops after some actions have already happened.
- Review classification: Objective and next step retained; live completion not inferred.

### 35. Recover from a Partial Apply
- Saved objective: Diagnose a supplied partial-apply failure and produce a new plan based on preserved state and live inventory.
- Entry prerequisite / boundary: Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: preserved failure evidence and inventory or case study.
- Next step: Next, bring replacement, drift and recovery evidence together in a structured change review.
- Review classification: Objective and next step retained; live completion not inferred.

### 36. Workshop: Complete a Change Review
- Saved objective: Complete documented reviews for a normal change, controlled drift and an unexpected replacement.
- Entry prerequisite / boundary: Known managed inventory and reviewed baseline for real drift/import/recovery; fixture/mocked review is not live proof. Bring: normal-change, drift and replacement evidence or case studies.
- Next step: Next, package that evidence so teammates can review infrastructure intent in version control.
- Review classification: Objective and next step retained; live completion not inferred.

### 37. Organize Pull Requests Around Infrastructure Intent
- Saved objective: Draft a pull request that communicates the reason, scope, expected actions, risk and verification for a change.
- Entry prerequisite / boundary: Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: one scoped change and expected verification.
- Next step: Next, automate formatting and validation so basic configuration checks accompany review.
- Review classification: Objective and next step retained; live completion not inferred.

### 38. Automate Formatting and Validation
- Saved objective: Create a minimal CI workflow that checks formatting and validates Terraform configuration.
- Entry prerequisite / boundary: Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: pinned roots, lock files and no-backend check instructions.
- Next step: Next, consider how a cloud-connected run would authenticate without exposing broad credentials.
- Review classification: Objective and next step retained; live completion not inferred.

### 39. Authenticate and Scope Cloud-Connected Runs
- Saved objective: Design a scoped authentication path for a trusted cloud-connected CI run.
- Entry prerequisite / boundary: Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: trusted workflow scope and proposed role boundary.
- Next step: Next, tie review to the exact commit, environment, inputs and plan that will be applied.
- Review classification: Objective and next step retained; live completion not inferred.

### 40. Bind Review to the Applied Change
- Saved objective: Record and verify the identity of a reviewed saved plan before applying it.
- Entry prerequisite / boundary: Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: change identity and approval-record template.
- Next step: Next, use that process to move one tested application version from development to staging.
- Review classification: Objective and next step retained; live completion not inferred.

### 41. Promote a Version and Verify Both Environments
- Saved objective: Deploy a pinned application version to development, verify it and promote that same version to staging.
- Entry prerequisite / boundary: Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: both pinned release manifests and expected health values.
- Next step: Next, run the complete team change process with checks, review and recorded verification.
- Review classification: Objective and next step retained; live completion not inferred.

### 42. Workshop: Run the Team Change Process
- Saved objective: Complete one reviewed development-to-staging change with CI checks, protected plan evidence and post-apply health verification.
- Entry prerequisite / boundary: Reviewed Git context and scoped identity design; no cloud-connected workflow installed or executed by this review. Bring: documented dev-to-staging promotion and review record.
- Next step: Next, check whether the whole repository is ready for someone else to use from a clean checkout.
- Review classification: Objective and next step retained; live completion not inferred.

### 43. Review the Final Repository Contract
- Saved objective: Check the completed repository against its required structure, controls, prerequisites and operating instructions.
- Entry prerequisite / boundary: Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: tracked root, module, lock and operating docs.
- Next step: Next, test those instructions by deploying both environments from a clean checkout.
- Review classification: Objective and next step retained; live completion not inferred.

### 44. Deploy from a Clean Checkout
- Saved objective: Reproduce both environments from a fresh checkout and verify their outputs, health responses and no-change plans.
- Entry prerequisite / boundary: Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: clean checkout and distinct approved input sets.
- Next step: Next, prove that a development change stays scoped and that drift can be reconciled.
- Review classification: Objective and next step retained; live completion not inferred.

### 45. Prove Change and Drift Handling
- Saved objective: Demonstrate a development-only change, staging independence and a documented drift reconciliation.
- Entry prerequisite / boundary: Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: baseline/tag-change and drift decision records.
- Next step: Next, prepare a destroy plan that makes every proposed deletion visible before execution.
- Review classification: Objective and next step retained; live completion not inferred.

### 46. Prepare and Review a Destroy Plan
- Saved objective: Generate and review a saved destroy plan for an identified environment without executing it.
- Entry prerequisite / boundary: Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: workload inventory and retained-backend boundary.
- Next step: Next, destroy each application environment in order and check what remains in AWS.
- Review classification: Objective and next step retained; live completion not inferred.

### 47. Destroy in Order and Check for Leftovers
- Saved objective: Destroy the application environments separately and reconcile the post-destroy AWS inventory.
- Entry prerequisite / boundary: Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: separately approved destroy evidence and residual inventory.
- Next step: Next, assemble the deployment, change, recovery and cleanup evidence into a handover another operator can follow.
- Review classification: Objective and next step retained; live completion not inferred.

### 48. Final Project: Demonstrate Repeatability and Handover
- Saved objective: Deliver a reusable repository and evidence pack that another learner can use to reproduce and safely retire the lab.
- Entry prerequisite / boundary: Completed repository contract plus separately recorded live results for deployment, retirement and handover; mocks alone are insufficient. Bring: clean-checkout, recovery and teardown records or clearly marked gaps.
- Next step: The guided course is complete. Next, use your repository and runbooks to repeat the workflow independently before exploring optional architecture extensions.
- Review classification: Objective and next step retained; live completion not inferred.
