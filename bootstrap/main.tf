variable "bucket_suffix" {
  description = "Unique lowercase suffix identifying this lab."
  type        = string
  nullable    = false
  validation {
    condition     = can(regex("^[a-z0-9]{6,12}$", var.bucket_suffix))
    error_message = "Use 6–12 lowercase letters or digits."
  }
}

resource "aws_s3_bucket" "state" {
  force_destroy = false
  bucket        = "tfstate-${var.aws_account_id}-${var.aws_region}-${var.bucket_suffix}"

  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_s3_bucket_versioning" "state" {
  bucket = aws_s3_bucket.state.id
  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "state" {
  bucket = aws_s3_bucket.state.id
  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "state" {
  bucket                  = aws_s3_bucket.state.id
  block_public_acls       = true
  ignore_public_acls      = true
  block_public_policy     = true
  restrict_public_buckets = true
}

output "state_bucket_name" {
  description = "Backend bucket name; this does not grant access."
  value       = aws_s3_bucket.state.bucket
}
