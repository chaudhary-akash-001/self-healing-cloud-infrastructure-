# System Architecture

## 1. Overview

Self-Healing Cloud Infrastructure uses an event-driven architecture to monitor cloud infrastructure, detect abnormal conditions, and evaluate recovery actions.

The solution combines Python monitoring, AWS managed services, and Terraform.

## 2. High-Level Architecture

```mermaid
flowchart TB
    A[Python System Monitor] --> B[Health Checks]
    B --> C[Amazon EC2]
    C --> D[Amazon CloudWatch]
    D --> E[CloudWatch Alarm]
    E --> F[Amazon SNS]
    F --> G[AWS Lambda]
    G --> H[Recovery Decision Engine]
    H --> I[Recovery Verification]
    G --> J[CloudWatch Logs]
    K[Terraform] --> C
    K --> D
    K --> F
    K --> G
    L[AWS IAM] --> G

## 3. Recovery Workflow

1. EC2 generates infrastructure metrics.
2. CloudWatch evaluates CPU utilization.
3. CloudWatch triggers an alarm when the threshold is exceeded.
4. SNS sends the alarm notification to Lambda.
5. Lambda validates the alarm notification.
6. The recovery engine evaluates the issue.
7. IAM permissions are checked.
8. Recovery results are recorded in CloudWatch Logs.

## 4. AWS Component Responsibilities

| Component | Responsibility |
|---|---|
| EC2 | Hosts the monitoring infrastructure |
| CloudWatch | Collects metrics and evaluates alarms |
| SNS | Delivers alarm notifications |
| Lambda | Processes recovery events |
| IAM | Controls AWS permissions |
| CloudWatch Logs | Stores execution records |
| Terraform | Manages infrastructure resources |

## 5. Recovery Safety

Automatic EC2 reboot is currently disabled.

The Lambda function operates in dry-run mode, verifies reboot permissions, and records recovery recommendations without rebooting the instance.

## 6. Infrastructure Management

Terraform manages AWS infrastructure through version-controlled configuration files.

This enables repeatable deployments and infrastructure management.

## 7. Future Improvements

- Automated recovery with safety controls
- Live recovery verification
- Additional CloudWatch alarms
- Improved failure detection
- CI/CD integration
