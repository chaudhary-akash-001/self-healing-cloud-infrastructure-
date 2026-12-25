terraform {
  required_version = ">= 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "ap-southeast-2"
}

# Customer-managed KMS key for SNS encryption
resource "aws_kms_key" "sns_encryption" {
  description             = "Customer-managed KMS key for Self-Healing Cloud SNS"
  enable_key_rotation     = true
  deletion_window_in_days = 7

  tags = {
    Name        = "self-healing-sns-encryption"
    Environment = "production"
    Project     = "self-healing-cloud-infrastructure"
  }
}

resource "aws_kms_alias" "sns_encryption" {
  name          = "alias/self-healing-sns"
  target_key_id = aws_kms_key.sns_encryption.key_id
}

# Encrypted SNS alert topic
resource "aws_sns_topic" "alerts" {
  name              = "self-healing-cloud-alerts"
  kms_master_key_id = aws_kms_key.sns_encryption.arn
}

# Monitoring EC2 instance
resource "aws_instance" "monitor" {
  ami                         = "ami-0b987af074c2b722b"
  instance_type               = "t3.micro"
  subnet_id                   = "subnet-06fecf24525758b86"
  key_name                    = "self-healing-cloud-key"
  vpc_security_group_ids      = ["sg-00eff44c565e9879e"]
  associate_public_ip_address = false
  iam_instance_profile        = "CloudWatchAgentServerRole"

  metadata_options {
    http_endpoint = "enabled"
    http_tokens   = "required"
  }

  root_block_device {
    encrypted = true
  }

  tags = {
    Name = "self-healing-cloud-monitor"
  }

  lifecycle {
    prevent_destroy = true
  }
}
