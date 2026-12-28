terraform { required_providers { aws = { source="hashicorp/aws", version="~> 5.0" } } }
provider "aws" { region = var.region }
variable "region" { default="ap-southeast-2" } # Sydney
variable "bucket_name" { description="Unique S3 bucket name" }
resource "aws_s3_bucket" "site" { bucket=var.bucket_name }
resource "aws_cloudfront_distribution" "cdn" {
  enabled=true
  origin { domain_name=aws_s3_bucket.site.bucket_regional_domain_name, origin_id="s3" }
  default_cache_behavior { target_origin_id="s3", viewer_protocol_policy="redirect-to-https", allowed_methods=["GET","HEAD"], cached_methods=["GET","HEAD"], forwarded_values { query_string=false, cookies { forward="none" } } }
  restrictions { geo_restriction { restriction_type="none" } }
  viewer_certificate { cloudfront_default_certificate=true }
}
resource "aws_lambda_function" "api" {
  function_name="resume-visits-api", runtime="python3.12", handler="handler.lambda_handler"
  filename="api.zip", role=aws_iam_role.lambda.arn
}
resource "aws_iam_role" "lambda" { name="resume-lambda-role", assume_role_policy=jsonencode({Version="2012-10-17",Statement=[{Effect="Allow",Principal={Service="lambda.amazonaws.com"},Action="sts:AssumeRole"}]}) }
resource "aws_apigatewayv2_api" "api" { name="resume-api", protocol_type="HTTP" }
output "cdn_domain" { value=aws_cloudfront_distribution.cdn.domain_name }
