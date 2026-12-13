locals {
  releases     = jsondecode(file("${path.module}/releases/manifest.json"))
  release      = try(local.releases[var.app_version], null)
  release_path = local.release == null ? null : "${path.module}/releases/${local.release.file}"
}

resource "aws_iam_role" "app_runtime" {
  name = "${local.prefix}-runtime"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Action    = "sts:AssumeRole"
      Principal = { Service = "ec2.amazonaws.com" }
    }]
  })
  tags = local.tags
}

resource "aws_iam_role_policy_attachment" "ssm_core" {
  role       = aws_iam_role.app_runtime.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore"
}

resource "aws_iam_instance_profile" "app_runtime" {
  name = "${local.prefix}-runtime"
  role = aws_iam_role.app_runtime.name
  tags = local.tags
}

resource "aws_instance" "app" {
  ami                         = var.ami_id
  instance_type               = var.instance_type
  subnet_id                   = aws_subnet.app.id
  vpc_security_group_ids      = [aws_security_group.app.id]
  associate_public_ip_address = true
  iam_instance_profile        = aws_iam_instance_profile.app_runtime.name
  user_data_replace_on_change = true
  user_data = local.release == null ? null : templatefile("${path.module}/app.sh.tftpl", {
    app_b64     = filebase64(local.release_path)
    environment = var.environment
    sha256      = local.release.sha256
  })

  root_block_device {
    encrypted             = true
    delete_on_termination = true
    volume_type           = "gp3"
  }

  metadata_options {
    http_endpoint               = "enabled"
    http_tokens                 = "required"
    http_put_response_hop_limit = 1
  }

  tags = merge(local.tags, { Name = "${local.prefix}-app", AppVersion = var.app_version, LabNote = var.lab_note })
  depends_on = [
    aws_iam_role_policy_attachment.ssm_core,
    aws_route.internet,
    aws_route_table_association.app,
    aws_vpc_security_group_egress_rule.https,
  ]

  lifecycle {
    precondition {
      condition     = local.release == null ? false : filesha256(local.release_path) == local.release.sha256
      error_message = "The selected executable must match its reviewed SHA-256."
    }
  }
}
