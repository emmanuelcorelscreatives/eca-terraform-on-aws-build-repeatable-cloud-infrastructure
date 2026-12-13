variable "lab_id" {
  description = "Distinct operator-chosen short lab identifier for account-wide IAM names."
  type        = string
  nullable    = false
}

variable "allowed_client_cidr" {
  description = "Approved client IPv4 /32."
  type        = string
  nullable    = false
}

variable "ami_id" {
  description = "Approved region-specific Amazon Linux 2023 AMI with Python 3 and SSM Agent."
  type        = string
  nullable    = false
}

variable "instance_type" {
  description = "Lab-approved EC2 type compatible with the AMI architecture."
  type        = string
  nullable    = false
}

variable "app_version" {
  description = "Vendored application release to deploy."
  type        = string
  nullable    = false
}

variable "lab_note" {
  description = "Non-sensitive EC2 tag for the environment-scoping exercise."
  type        = string
  default     = "baseline"
  nullable    = false

  validation {
    condition     = contains(["baseline", "dev-trial"], var.lab_note)
    error_message = "Use the course fixture value baseline or dev-trial."
  }
}
