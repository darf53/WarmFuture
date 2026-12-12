variable "domain_name" {
  description = "Main domain of the website. Its Route 53 hosted zone must already exist."
  type        = string
  default     = "warmfuture.be"
}

variable "aws_region" {
  description = "Region for the website bucket."
  type        = string
  default     = "eu-west-1"
}

variable "bucket_name" {
  description = "Name of the S3 bucket that holds the website files."
  type        = string
  default     = "warmfuture-website"
}

variable "github_repository" {
  description = "GitHub repository (owner/name) that is allowed to deploy."
  type        = string
  default     = "darf53/WarmFuture"
}

variable "github_owner_id" {
  description = "Numeric ID of the GitHub account that owns the repository (gh api repos/OWNER/REPO --jq .owner.id)."
  type        = number
  default     = 4048398
}

variable "github_repository_id" {
  description = "Numeric ID of the GitHub repository (gh api repos/OWNER/REPO --jq .id)."
  type        = number
  default     = 1493777395
}

variable "github_environment" {
  description = "GitHub Actions environment the deploy job runs in."
  type        = string
  default     = "production"
}

variable "create_github_oidc_provider" {
  description = "Create the GitHub OIDC identity provider. Set to false if the AWS account already has one."
  type        = bool
  default     = true
}
