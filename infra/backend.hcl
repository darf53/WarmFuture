# Terraform state bucket (create it once, see README.md step 1).
bucket       = "warmfuture-terraform-state"
key          = "website/terraform.tfstate"
region       = "eu-west-1"
encrypt      = true
use_lockfile = true # S3-native locking, no DynamoDB table needed
