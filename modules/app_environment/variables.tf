variable "environment" {
  description = "Environment name used in AWS names and tags."
  type        = string
  nullable    = false
  validation {
    condition     = contains(["dev", "staging"], var.environment)
    error_message = "Select dev or staging."
  }
}

variable "lab_id" {
  description = "Operator-chosen identifier, unique per lab in the account."
  type        = string
  nullable    = false
  validation {
    condition     = can(regex("^[a-z][a-z0-9]{5,15}$", var.lab_id))
    error_message = "Use 6–16 lowercase letters or digits, starting with a letter."
  }
}

variable "vpc_cidr" {
  description = "Canonical lab IPv4 /16. The application subnet is derived from it."
  type        = string
  nullable    = false
  validation {
    condition     = try(endswith(var.vpc_cidr, "/16") && "${cidrhost(var.vpc_cidr, 0)}/16" == var.vpc_cidr && can(cidrnetmask(var.vpc_cidr)), false)
    error_message = "Supply a canonical IPv4 /16 network."
  }
}

variable "allowed_client_cidr" {
  description = "Approved single client address in IPv4 /32 notation."
  type        = string
  nullable    = false
  validation {
    condition     = try(cidrnetmask(var.allowed_client_cidr) == "255.255.255.255", false)
    error_message = "Only an approved IPv4 /32 client address is permitted."
  }
}

variable "ami_id" {
  description = "Reviewed Amazon Linux 2023 AMI, pinned per region."
  type        = string
  nullable    = false
  validation {
    condition     = can(regex("^ami-[a-f0-9]{17}$", var.ami_id))
    error_message = "Use a region-specific AMI ID in long format."
  }
}

variable "instance_type" {
  description = "EC2 type matching the AMI architecture."
  type        = string
  nullable    = false
}

variable "app_version" {
  description = "Exact version of a vendored, checksummed executable."
  type        = string
  nullable    = false
  validation {
    condition     = contains(keys(local.releases), var.app_version)
    error_message = "Select a version named in releases/manifest.json; moving labels are not allowed."
  }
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
