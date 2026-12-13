terraform {
  required_version = ">= 1.14.6, < 2.0.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "6.0.0"
    }
  }
}

provider "aws" {
  region              = var.aws_region
  allowed_account_ids = [var.aws_account_id]
}

variable "aws_region" {
  description = "Approved deployment region (commercial AWS partition)."
  type        = string
  nullable    = false
}

variable "aws_account_id" {
  description = "Authorized sandbox AWS account ID. Not a credential."
  type        = string
  nullable    = false
  validation {
    condition     = can(regex("^[0-9]{12}$", var.aws_account_id))
    error_message = "Specify a 12-digit sandbox account ID."
  }
}
