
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

# Verify AWS account identity
data "aws_caller_identity" "current" {}

output "aws_account_id" {
  description = "AWS Account ID"
  value       = data.aws_caller_identity.current.account_id
}

output "aws_caller_arn" {
  description = "Currently authenticated AWS identity"
  value       = data.aws_caller_identity.current.arn
}

# Existing EC2 instance
resource "aws_instance" "monitor" {
  ami                         = "ami-0b987af074c2b722b"
  instance_type               = "t3.micro"
  subnet_id                   = "subnet-06fecf24525758b86"
  key_name                    = "self-healing-cloud-key"
  vpc_security_group_ids      = ["sg-00eff44c565e9879e"]
  associate_public_ip_address = true
  iam_instance_profile        = "CloudWatchAgentServerRole"

  monitoring = false

  root_block_device {
    volume_size           = 8
    volume_type           = "gp3"
    encrypted             = false
    delete_on_termination = true
  }

  credit_specification {
    cpu_credits = "unlimited"
  }

  tags = {
    Name = "self-healing-cloud-monitor"
  }

  lifecycle {
    prevent_destroy = true
  }
}
# SNS topic for CloudWatch alerts

resource "aws_sns_topic" "alerts" {
  name = "self-healing-cloud-alerts"
}