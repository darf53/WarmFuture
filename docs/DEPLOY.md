# Deploying the website to AWS

Every push to `main` runs `.github/workflows/deploy.yml`, which uploads the site
to an S3 bucket and clears the CloudFront cache. You can also start it by hand:
GitHub → **Actions** → **Deploy website to S3** → **Run workflow**.

GitHub logs in to AWS with a short-lived role (OIDC). No AWS access keys are
stored in GitHub.

## One-time AWS setup

Replace `<ACCOUNT_ID>`, `<BUCKET>` and `<DISTRIBUTION_ID>` with your values.
A region close to Belgium is fine, for example `eu-west-1` (Ireland).

### 1. S3 bucket

1. S3 → **Create bucket**, e.g. `warmfuture-website`.
2. Keep **Block all public access** switched on. Visitors reach the files
   through CloudFront, not directly.

### 2. HTTPS certificate

1. Certificate Manager, **in region us-east-1 (N. Virginia)**: CloudFront only
   uses certificates from that region.
2. **Request certificate** for `warmfuture.be` and `www.warmfuture.be`
   (your domain), DNS validation. Add the CNAME records it shows at your
   domain registrar and wait until the status is **Issued**.

### 3. CloudFront distribution

1. CloudFront → **Create distribution**.
2. Origin: your S3 bucket. Origin access: **Origin access control (OAC)**,
   create a new one, and let CloudFront update the bucket policy (or copy the
   policy it shows into the bucket's permissions).
3. Viewer protocol policy: **Redirect HTTP to HTTPS**.
4. Alternate domain names: `warmfuture.be`, `www.warmfuture.be`.
   Custom SSL certificate: the one from step 2.
5. Default root object: `index.html`.
6. Add a **CloudFront Function** (viewer request) so `/en/` and `/fr/` open
   their `index.html`:

   ```js
   function handler(event) {
     var request = event.request;
     var uri = request.uri;
     if (uri.endsWith('/')) {
       request.uri += 'index.html';
     } else if (!uri.includes('.')) {
       request.uri += '/index.html';
     }
     return request;
   }
   ```

7. At your domain registrar, point `www` (CNAME) to the distribution's
   `xxxx.cloudfront.net` name. For the bare domain you need ALIAS/ANAME
   support at your registrar, or move DNS to Route 53.

### 4. Let GitHub deploy (OIDC role)

1. IAM → **Identity providers** → **Add provider** → OpenID Connect.
   Provider URL `https://token.actions.githubusercontent.com`,
   audience `sts.amazonaws.com`.
2. IAM → **Roles** → **Create role** → Web identity → that provider.
   Name it e.g. `github-warmfuture-deploy`. Trust policy (only the `main`
   branch of this repository may use it):

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [{
       "Effect": "Allow",
       "Principal": { "Federated": "arn:aws:iam::<ACCOUNT_ID>:oidc-provider/token.actions.githubusercontent.com" },
       "Action": "sts:AssumeRoleWithWebIdentity",
       "Condition": {
         "StringEquals": { "token.actions.githubusercontent.com:aud": "sts.amazonaws.com" },
         "StringLike": { "token.actions.githubusercontent.com:sub": "repo:darf53/WarmFuture:environment:production" }
       }
     }]
   }
   ```

3. Permissions (inline policy), only what the deploy needs:

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       { "Effect": "Allow", "Action": "s3:ListBucket", "Resource": "arn:aws:s3:::<BUCKET>" },
       { "Effect": "Allow", "Action": ["s3:PutObject", "s3:DeleteObject"], "Resource": "arn:aws:s3:::<BUCKET>/*" },
       { "Effect": "Allow", "Action": "cloudfront:CreateInvalidation", "Resource": "arn:aws:cloudfront::<ACCOUNT_ID>:distribution/<DISTRIBUTION_ID>" }
     ]
   }
   ```

### 5. GitHub settings

1. Repository → **Settings** → **Environments** → **New environment**
   `production`. Under **Deployment branches**, allow only `main`.
2. Repository → **Settings** → **Secrets and variables** → **Actions** →
   **Variables** tab. Add:

   | Name | Example |
   |---|---|
   | `AWS_ROLE_ARN` | `arn:aws:iam::<ACCOUNT_ID>:role/github-warmfuture-deploy` |
   | `AWS_REGION` | `eu-west-1` |
   | `S3_BUCKET` | `warmfuture-website` |
   | `CLOUDFRONT_DISTRIBUTION_ID` | `E1234ABCD5678` |

   These are not secrets: the role can only be used from this repository's
   `production` environment.

## Updating the site

1. Change the Dutch text in `index.html` (or styles in `styles.css`).
2. Run `python3 tools/build_translations.py` to rebuild `en/` and `fr/`.
   The deploy stops with an error if you forget this.
3. Commit and push to `main`. The site is live a minute or two later.
