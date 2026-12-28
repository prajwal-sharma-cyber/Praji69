# Serverless Resume Site
## How to access this project
Static resume site (S3 + CloudFront style) with a serverless visitor-counter API (Lambda + API Gateway style), Terraform infrastructure, and GitHub Actions CI/CD. No cloud deploy needed to try it.
### Run locally (1 minute)
```bash
cd api && python3 local_server.py
# open http://localhost:8000
```
### Test
```bash
python3 -m unittest discover -s tests -v
```
Sample output: `{"visits": 1, "owner": "Prajwal Sharma", "service": "serverless-resume-api"}`
### Deploy to AWS (your account, costs may apply)
Zip api/handler.py as terraform/api.zip, set bucket_name, then `cd terraform && terraform init && terraform apply`. CI workflow tests on every push; add AWS OIDC role to enable deploy step.
## Demo
Watch `demo/index.html` in this folder (32s video, real local run).
