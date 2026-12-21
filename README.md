# Self-Healing Cloud Infrastructure

A Python and AWS-based cloud infrastructure monitoring and recovery project designed to detect infrastructure health issues, evaluate recovery actions, and process alerts through serverless AWS services.

## Project Overview

This project demonstrates how cloud monitoring, event notifications, serverless computing, and Infrastructure as Code can work together to support infrastructure reliability.

It combines local Python monitoring with AWS services to detect potential infrastructure problems and recommend recovery actions.

## Architecture

The project uses the following AWS components:

- Amazon EC2 – Hosts the monitoring environment.
- Amazon CloudWatch – Monitors infrastructure metrics and evaluates alarms.
- Amazon SNS – Distributes alert notifications.
- AWS Lambda – Processes alarm notifications and evaluates recovery actions.
- AWS IAM – Controls permissions for AWS resources.
- Terraform – Provisions and manages cloud infrastructure.

### Recovery Workflow

1. Infrastructure metrics are monitored.
2. CloudWatch evaluates configured alarm thresholds.
3. An alarm notification is published to SNS.
4. SNS invokes the recovery Lambda function.
5. Lambda analyzes the alarm information.
6. The recovery handler evaluates the appropriate recovery decision.
7. Recovery results are logged.

## Technologies Used

- Python
- AWS EC2
- Amazon CloudWatch
- Amazon SNS
- AWS Lambda
- AWS IAM
- Terraform
- Git and GitHub
- Ubuntu Linux

## Key Features

### Infrastructure Monitoring
- CPU utilization monitoring
- RAM utilization monitoring
- Disk utilization monitoring
- Configurable health thresholds

### Recovery Management
- Recovery decision logic
- Alert investigation
- Recovery recommendations
- Recovery verification and logging

### AWS Integration
- CloudWatch alarm integration
- SNS notification processing
- Lambda-based recovery handler
- IAM-controlled EC2 permissions

### Infrastructure as Code
- Terraform-managed AWS resources
- Repeatable infrastructure configuration
- Version-controlled infrastructure files

## Recovery Safety

The Lambda recovery handler currently operates in dry-run mode.

The ENABLE_AUTO_REBOOT setting is false, so actual EC2 reboot operations are disabled.

The handler verifies permissions and records recovery recommendations without performing an actual reboot.

## Project Structure

```text
self-healing-cloud-infrastructure/
│
├── src/
│   ├── monitoring/
│   └── recovery/
│
├── lambda/
│   └── recovery_handler/
│       ├── lambda_function.py
│       └── function.zip
│
├── terraform/
│   ├── main.tf
│   ├── lambda.tf
│   └── monitoring.tf
│
├── docs/
├── requirements.txt
├── .gitignore
└── README.md
```

## Deployment

### Prerequisites

- Python 3
- AWS CLI
- Terraform
- AWS account with appropriate permissions
- Git

### Configure AWS CLI

```bash
aws configure
```

### Initialize Terraform

```bash
terraform -chdir=terraform init
```

### Validate Configuration

```bash
terraform -chdir=terraform validate
```

### Review Infrastructure Changes

```bash
terraform -chdir=terraform plan
```

### Apply Infrastructure

```bash
terraform -chdir=terraform apply
```

Review the proposed changes before approving deployment.

## Testing

The recovery handler has been tested using simulated SNS alarm notifications.

Verified results include:

- SNS successfully invokes the Lambda handler.
- Lambda receives and processes alarm information.
- Recovery decision returns RECOVERY_RECOMMENDED.
- EC2 reboot permission is verified.
- Dry-run mode prevents actual reboot operations.
- Execution logs are available in Amazon CloudWatch Logs.

## Future Improvements

- Controlled automated recovery execution
- Recovery verification through live infrastructure health checks
- Additional CloudWatch alarms
- Improved monitoring dashboards
- Expanded failure detection
- Automated testing and deployment pipelines

## Author

Akash Chaudhary

Cloud Engineering | AWS | Python | Terraform

---

**Note:** This project is developed for learning and demonstrating cloud engineering concepts. Review AWS resource configurations and potential costs before deployment.
