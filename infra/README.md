# Infrastructure (Terraform)

Creates everything the website needs on AWS:

| What | Resource |
|---|---|
| HTTPS certificate for `warmfuture.be` and `www.warmfuture.be` | ACM (us-east-1), validated through Route 53 |
| Private bucket with the website files | S3 `warmfuture-website` (eu-west-1), versioned |
| HTTPS, caching, `www` → bare domain redirect, `/en/` and `/fr/` | CloudFront + CloudFront Function |
| DNS records for `warmfuture.be` and `www` | Route 53 (existing hosted zone) |
| Login for GitHub Actions without stored keys | IAM OIDC provider + role `github-warmfuture-deploy` |

The website itself is deployed by GitHub Actions (`.github/workflows/deploy.yml`).
Terraform only manages the infrastructure: run it from your own machine when
the setup changes, which is rarely.

## Requirements

- Terraform 1.10 or newer (`brew install terraform` on a Mac)
- AWS CLI logged in as an admin (`aws sts get-caller-identity` works)

## First time

Run everything from this `infra/` folder.

### 1. Create the bucket for Terraform's state (once)

```bash
aws s3api create-bucket --bucket warmfuture-terraform-state --region eu-west-1 --create-bucket-configuration LocationConstraint=eu-west-1
```

```bash
aws s3api put-bucket-versioning --bucket warmfuture-terraform-state --versioning-configuration Status=Enabled
```

```bash
aws s3api put-public-access-block --bucket warmfuture-terraform-state --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

If that bucket name is taken, pick another one and change it in `backend.hcl`.

### 2. Check for things that already exist

- **GitHub OIDC provider:** if your AWS account already has one
  (IAM → Identity providers → `token.actions.githubusercontent.com`),
  add `create_github_oidc_provider = false` to a `terraform.tfvars` file.
- **Website bucket:** if you already created `warmfuture-website` by hand,
  let Terraform take it over after step 3:
  `terraform import aws_s3_bucket.site warmfuture-website`
- **DNS records:** if `warmfuture.be` or `www.warmfuture.be` already have
  A/AAAA records in Route 53, delete them first, or Terraform will stop
  with "record already exists". Do not touch the NS and SOA records.

### 3. Create everything

```bash
terraform init -backend-config=backend.hcl
```

```bash
terraform plan -out=tfplan
```

Read the plan (about 21 resources to add, nothing to change or destroy), then:

```bash
terraform apply tfplan
```

Creating the CloudFront distribution takes 5–15 minutes. Commit the
generated `.terraform.lock.hcl` file afterwards.

### 4. Give the values to GitHub

```bash
terraform output github_secrets
```

```bash
terraform output github_variables
```

In GitHub:

1. **Settings** → **Environments** → **New environment** `production`
   (Deployment branches: only `main`).
2. In that `production` environment, under **Environment secrets**, add
   `AWS_ROLE_ARN` and `CLOUDFRONT_DISTRIBUTION_ID` with the values from
   `github_secrets`. Secrets show as `***` in the public Actions logs, so your
   AWS account number and distribution ID stay hidden.
3. **Settings** → **Secrets and variables** → **Actions** → **Variables**:
   add the two values from `github_variables`.

### 5. First deploy

Push to `main`, or run **Actions** → **Deploy website to S3** → **Run workflow**.
Then open https://warmfuture.be.

## Later changes

Change the `.tf` files, then `terraform plan -out=tfplan` and
`terraform apply tfplan`. Do not change these resources by hand in the AWS
console: Terraform would undo it on the next apply.

## Costs (rough, at landing-page traffic)

- Route 53 hosted zone: about $0.50 per month (already paid since the domain is in Route 53)
- S3, CloudFront, certificate: a few cents per month, often within the free tier
