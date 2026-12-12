output "website_url" {
  value = "https://${var.domain_name}"
}

output "cloudfront_domain" {
  value = aws_cloudfront_distribution.site.domain_name
}

output "github_secrets" {
  description = "Values for GitHub > Settings > Environments > production > Environment secrets (masked in logs)"
  value = {
    AWS_ROLE_ARN = aws_iam_role.github_deploy.arn
  }
}

output "github_variables" {
  description = "Values for GitHub > Settings > Secrets and variables > Actions > Variables"
  value = {
    AWS_REGION                 = var.aws_region
    S3_BUCKET                  = aws_s3_bucket.site.bucket
    CLOUDFRONT_DISTRIBUTION_ID = aws_cloudfront_distribution.site.id
  }
}
