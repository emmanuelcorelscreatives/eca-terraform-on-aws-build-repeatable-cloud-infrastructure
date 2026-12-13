module "app_environment" {
  source = "../../modules/app_environment"

  environment         = "staging"
  vpc_cidr            = "10.43.0.0/16"
  lab_id              = var.lab_id
  allowed_client_cidr = var.allowed_client_cidr
  ami_id              = var.ami_id
  instance_type       = var.instance_type
  app_version         = var.app_version
  lab_note            = var.lab_note
}

output "health_url" {
  description = "Plain HTTP, for the approved sandbox client only."
  value       = module.app_environment.health_url
}

output "instance_id" {
  description = "EC2 instance identifier for Session Manager troubleshooting."
  value       = module.app_environment.instance_id
}
