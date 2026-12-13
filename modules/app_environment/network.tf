locals {
  prefix   = "${var.lab_id}-${var.environment}"
  app_port = 3000
  tags = {
    Environment = var.environment
    Lab         = var.lab_id
    Project     = "terraform-aws-lab"
  }
}

resource "aws_vpc" "lab" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true
  tags                 = merge(local.tags, { Name = "${local.prefix}-vpc" })
}

resource "aws_subnet" "app" {
  cidr_block = cidrsubnet(var.vpc_cidr, 8, 1)
  vpc_id     = aws_vpc.lab.id
  tags       = merge(local.tags, { Name = "${local.prefix}-app" })
}

resource "aws_internet_gateway" "lab" {
  vpc_id = aws_vpc.lab.id
  tags   = local.tags
}

resource "aws_route_table" "public" {
  vpc_id = aws_vpc.lab.id
  tags   = local.tags
}

resource "aws_route" "internet" {
  route_table_id         = aws_route_table.public.id
  destination_cidr_block = "0.0.0.0/0"
  gateway_id             = aws_internet_gateway.lab.id
}

resource "aws_route_table_association" "app" {
  subnet_id      = aws_subnet.app.id
  route_table_id = aws_route_table.public.id
}

resource "aws_security_group" "app" {
  name        = "${local.prefix}-app"
  description = "Lab HTTP from one approved client; no inbound SSH"
  vpc_id      = aws_vpc.lab.id
  tags        = local.tags
}

resource "aws_vpc_security_group_ingress_rule" "client" {
  security_group_id = aws_security_group.app.id
  cidr_ipv4         = var.allowed_client_cidr
  ip_protocol       = "tcp"
  from_port         = local.app_port
  to_port           = local.app_port
}

resource "aws_vpc_security_group_egress_rule" "https" {
  description       = "HTTPS for regional Systems Manager service endpoints"
  security_group_id = aws_security_group.app.id
  cidr_ipv4         = "0.0.0.0/0"
  ip_protocol       = "tcp"
  from_port         = 443
  to_port           = 443
}
