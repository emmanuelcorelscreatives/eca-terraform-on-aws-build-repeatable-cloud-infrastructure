# Terraform on AWS: Build Repeatable Cloud Infrastructure

Emmanuel Corels Academy

Turn a small AWS application deployment into infrastructure you can reproduce, change and hand over. You will extend one repository from your first Terraform plan through networking, an EC2 runtime, remote state, a reusable module and separate development and staging environments. Guided demonstrations and workshops help you connect each plan to real resources and each successful apply to an application health check. You will finish with a clean-checkout deployment record, reviewed changes, recovery notes and a careful teardown. Basic AWS, command-line and Git familiarity will help you get started. The core lab uses one instance per environment; it is a focused learning environment, not a highly available production architecture. AWS usage may incur charges, so the course includes cost planning and cleanup.

## Using these materials

Work through the modules in order. Each lesson page identifies its objective and supplied resources. Read setup instructions in each resource before running commands; examples can be lesson-specific rather than parts of one runnable application. Use an isolated practice environment and synthetic data, not production credentials or systems. Cloud and hosted-service exercises may incur charges; review prerequisites and cleanup instructions first.

Expected results in exercises are expectations, not a claim that a test was executed on your machine. Retain your observations and compare them with the stated checks.

## Clean-checkout Terraform reference

The [reference lab guide](docs/reference-lab.md) connects the course worksheets to the staged IaC: `bootstrap/` for the state bucket, `envs/dev/` and `envs/staging/` for independent roots, and `modules/app_environment/` for networking, EC2 and the pinned health service. Start with the credential-free formatting, schema validation, mocked plans and local HTTP checks. The guide distinguishes those checks from AWS-connected exercises and explains how to use the reference without overlaying it onto an earlier deployment.

See the [course-wide learner route](docs/learner-route.md) for prerequisites, next steps and evidence boundaries for all 48 lessons.

## Curriculum

### 1. Welcome and Prepare the AWS Lab

- [1. Course Introduction and Landing-Page Video](modules/01/lessons/01-course-introduction-and-landing-page-video/README.md)
- [2. Infrastructure as Code and the Terraform Workflow](modules/01/lessons/02-infrastructure-as-code-and-the-terraform-workflow/README.md)
- [3. Inspect the Supplied Application and Lab Design](modules/01/lessons/03-inspect-the-supplied-application-and-lab-design/README.md)
- [4. Prepare AWS Identity and Spending Controls](modules/01/lessons/04-prepare-aws-identity-and-spending-controls/README.md)
- [5. Install the Tools and Start the Repository](modules/01/lessons/05-install-the-tools-and-start-the-repository/README.md)
- [6. Workshop: Prove Lab Readiness](modules/01/lessons/06-workshop-prove-lab-readiness/README.md)

### 2. Providers, Resources and the First Reviewed Change

- [7. Configure the AWS Provider and Read the Schema](modules/02/lessons/07-configure-the-aws-provider-and-read-the-schema/README.md)
- [8. Declare Resources and Inspect Their Addresses](modules/02/lessons/08-declare-resources-and-inspect-their-addresses/README.md)
- [9. Use Variables, Locals and Validation](modules/02/lessons/09-use-variables-locals-and-validation/README.md)
- [10. Read Data Sources and Export Outputs](modules/02/lessons/10-read-data-sources-and-export-outputs/README.md)
- [11. Model Dependencies and Stable Resource Instances](modules/02/lessons/11-model-dependencies-and-stable-resource-instances/README.md)
- [12. Workshop: Review and Apply a Saved Plan](modules/02/lessons/12-workshop-review-and-apply-a-saved-plan/README.md)

### 3. Build Networking and Deploy the Supplied Application

- [13. Build an Environment-Specific VPC and Subnet](modules/03/lessons/13-build-an-environment-specific-vpc-and-subnet/README.md)
- [14. Add Routes and Internet Connectivity](modules/03/lessons/14-add-routes-and-internet-connectivity/README.md)
- [15. Restrict Access with Security Groups](modules/03/lessons/15-restrict-access-with-security-groups/README.md)
- [16. Provision the EC2 Runtime and Identity](modules/03/lessons/16-provision-the-ec2-runtime-and-identity/README.md)
- [17. Bootstrap a Pinned Application Version](modules/03/lessons/17-bootstrap-a-pinned-application-version/README.md)
- [18. Workshop: Verify and Troubleshoot the Deployment](modules/03/lessons/18-workshop-verify-and-troubleshoot-the-deployment/README.md)

### 4. Remote State, Locking and Collaboration

- [19. Understand State and Its Security Boundary](modules/04/lessons/19-understand-state-and-its-security-boundary/README.md)
- [20. Bootstrap the S3 Backend Separately](modules/04/lessons/20-bootstrap-the-s3-backend-separately/README.md)
- [21. Configure Native S3 Locking and Access](modules/04/lessons/21-configure-native-s3-locking-and-access/README.md)
- [22. Migrate Local State to the Backend](modules/04/lessons/22-migrate-local-state-to-the-backend/README.md)
- [23. Simulate a Second Collaborator](modules/04/lessons/23-simulate-a-second-collaborator/README.md)
- [24. Workshop: Document State Recovery](modules/04/lessons/24-workshop-document-state-recovery/README.md)

### 5. Reusable Modules and Separate Development and Staging

- [25. Extract a Focused Application Module](modules/05/lessons/25-extract-a-focused-application-module/README.md)
- [26. Design the Module Interface](modules/05/lessons/26-design-the-module-interface/README.md)
- [27. Refactor Without Recreating Resources](modules/05/lessons/27-refactor-without-recreating-resources/README.md)
- [28. Create Separate Environment Roots](modules/05/lessons/28-create-separate-environment-roots/README.md)
- [29. Understand Workspaces and Real Isolation](modules/05/lessons/29-understand-workspaces-and-real-isolation/README.md)
- [30. Workshop: Deploy Both Environments](modules/05/lessons/30-workshop-deploy-both-environments/README.md)

### 6. Plan Reviews, Drift and Safe Recovery

- [31. Read Replacement and Lifecycle Decisions](modules/06/lessons/31-read-replacement-and-lifecycle-decisions/README.md)
- [32. Detect a Controlled Out-of-Band Change](modules/06/lessons/32-detect-a-controlled-out-of-band-change/README.md)
- [33. Choose Whether to Revert or Adopt Drift](modules/06/lessons/33-choose-whether-to-revert-or-adopt-drift/README.md)
- [34. Import an Existing Lab Resource](modules/06/lessons/34-import-an-existing-lab-resource/README.md)
- [35. Recover from a Partial Apply](modules/06/lessons/35-recover-from-a-partial-apply/README.md)
- [36. Workshop: Complete a Change Review](modules/06/lessons/36-workshop-complete-a-change-review/README.md)

### 7. Version-Controlled Collaboration and Release Workflow

- [37. Organize Pull Requests Around Infrastructure Intent](modules/07/lessons/37-organize-pull-requests-around-infrastructure-intent/README.md)
- [38. Automate Formatting and Validation](modules/07/lessons/38-automate-formatting-and-validation/README.md)
- [39. Authenticate and Scope Cloud-Connected Runs](modules/07/lessons/39-authenticate-and-scope-cloud-connected-runs/README.md)
- [40. Bind Review to the Applied Change](modules/07/lessons/40-bind-review-to-the-applied-change/README.md)
- [41. Promote a Version and Verify Both Environments](modules/07/lessons/41-promote-a-version-and-verify-both-environments/README.md)
- [42. Workshop: Run the Team Change Process](modules/07/lessons/42-workshop-run-the-team-change-process/README.md)

### 8. Capstone, Safe Destruction and Repository Handover

- [43. Review the Final Repository Contract](modules/08/lessons/43-review-the-final-repository-contract/README.md)
- [44. Deploy from a Clean Checkout](modules/08/lessons/44-deploy-from-a-clean-checkout/README.md)
- [45. Prove Change and Drift Handling](modules/08/lessons/45-prove-change-and-drift-handling/README.md)
- [46. Prepare and Review a Destroy Plan](modules/08/lessons/46-prepare-and-review-a-destroy-plan/README.md)
- [47. Destroy in Order and Check for Leftovers](modules/08/lessons/47-destroy-in-order-and-check-for-leftovers/README.md)
- [48. Final Project: Demonstrate Repeatability and Handover](modules/08/lessons/48-final-project-demonstrate-repeatability-and-handover/README.md)
