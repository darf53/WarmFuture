# Deploying the website to AWS

Every push to `main` runs `.github/workflows/deploy.yml`, which uploads the site
to an S3 bucket and clears the CloudFront cache. You can also start it by hand:
GitHub → **Actions** → **Deploy website to S3** → **Run workflow**.

GitHub logs in to AWS with a short-lived role (OIDC). No AWS access keys are
stored in GitHub.

## One-time AWS setup

All AWS resources (bucket, certificate, CloudFront, DNS records and the
GitHub deploy role) are created with Terraform. Follow
[`infra/README.md`](../infra/README.md).

## Updating the site

1. Change the Dutch text in `index.html` (or styles in `styles.css`).
2. Run `python3 tools/build_translations.py` to rebuild `en/` and `fr/`.
   The deploy stops with an error if you forget this.
3. Commit and push to `main`. The site is live a minute or two later.
