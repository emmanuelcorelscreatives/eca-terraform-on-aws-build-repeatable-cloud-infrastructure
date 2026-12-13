mock_provider "aws" {}

variables {
  aws_region     = "us-east-2"
  aws_account_id = "000000000000"
  bucket_suffix  = "sample123"
}

run "backend_controls" {
  command = plan

  assert {
    condition     = aws_s3_bucket.state.bucket == "tfstate-000000000000-us-east-2-sample123" && !aws_s3_bucket.state.force_destroy
    error_message = "The dedicated bucket must use the expected name and must not force-delete objects."
  }
  assert {
    condition     = one(aws_s3_bucket_versioning.state.versioning_configuration).status == "Enabled" && one(one(aws_s3_bucket_server_side_encryption_configuration.state.rule).apply_server_side_encryption_by_default).sse_algorithm == "AES256"
    error_message = "State recovery requires versioning and encrypted storage."
  }
  assert {
    condition     = alltrue([aws_s3_bucket_public_access_block.state.block_public_acls, aws_s3_bucket_public_access_block.state.ignore_public_acls, aws_s3_bucket_public_access_block.state.block_public_policy, aws_s3_bucket_public_access_block.state.restrict_public_buckets])
    error_message = "Enable all four public access controls."
  }
}
