mock_provider "aws" {}

variables {
  environment         = "dev"
  lab_id              = "sample1"
  vpc_cidr            = "10.42.0.0/16"
  allowed_client_cidr = "192.0.2.10/32"
  ami_id              = "ami-00000000000000000"
  instance_type       = "t3.micro"
  app_version         = "1.0.0"
}

run "development_controls" {
  command = plan

  assert {
    condition     = aws_subnet.app.cidr_block == "10.42.1.0/24" && aws_route.internet.destination_cidr_block == "0.0.0.0/0"
    error_message = "Development subnet and internet route do not match the lab design."
  }
  assert {
    condition     = aws_vpc_security_group_ingress_rule.client.cidr_ipv4 == "192.0.2.10/32" && aws_vpc_security_group_ingress_rule.client.from_port == 3000 && aws_vpc_security_group_ingress_rule.client.to_port == 3000
    error_message = "Ingress must be restricted to the selected client's TCP application port."
  }
  assert {
    condition     = one(aws_instance.app.metadata_options).http_tokens == "required" && one(aws_instance.app.root_block_device).encrypted && aws_instance.app.associate_public_ip_address
    error_message = "Require IMDSv2, root-volume encryption and the selected public lab path."
  }
  assert {
    condition     = aws_instance.app.user_data_replace_on_change && strcontains(aws_instance.app.user_data, filesha256("releases/health-1.0.0.py")) && strcontains(aws_instance.app.user_data, "Environment=LAB_ENVIRONMENT=dev")
    error_message = "Pinned development bootstrap must embed the expected integrity check and environment."
  }
}

run "staging_promotion" {
  command = plan
  variables {
    environment = "staging"
    vpc_cidr    = "10.43.0.0/16"
    app_version = "1.1.0"
  }

  assert {
    condition     = aws_subnet.app.cidr_block == "10.43.1.0/24" && aws_iam_role.app_runtime.name == "sample1-staging-runtime" && aws_instance.app.tags.LabNote == "baseline"
    error_message = "Staging must use its own subnet and IAM name and retain its baseline note."
  }
  assert {
    condition     = strcontains(aws_instance.app.user_data, filebase64("releases/health-1.1.0.py")) && strcontains(aws_instance.app.user_data, "Environment=LAB_ENVIRONMENT=staging")
    error_message = "Staging must render its selected release and environment without editing the shared implementation."
  }
}

run "reject_world_ingress" {
  command = plan
  variables {
    allowed_client_cidr = "0.0.0.0/0"
  }
  expect_failures = [var.allowed_client_cidr]
}

run "reject_moving_release" {
  command = plan
  variables {
    app_version = "latest"
  }
  expect_failures = [var.app_version]
}

run "reject_noncanonical_network" {
  command = plan
  variables {
    vpc_cidr = "10.42.1.0/16"
  }
  expect_failures = [var.vpc_cidr]
}

run "development_tag_exercise" {
  command = plan
  variables {
    lab_note = "dev-trial"
  }
  assert {
    condition     = aws_instance.app.tags.LabNote == "dev-trial" && !contains(keys(aws_vpc.lab.tags), "LabNote") && aws_instance.app.tags.AppVersion == "1.0.0"
    error_message = "The workshop note belongs to the dev EC2 instance, not the VPC or release pin."
  }
}
