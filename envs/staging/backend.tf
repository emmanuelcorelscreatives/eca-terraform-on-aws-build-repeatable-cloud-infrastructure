terraform {
  backend "s3" {
    key          = "envs/staging/terraform.tfstate"
    use_lockfile = true
    encrypt      = true
  }
}
