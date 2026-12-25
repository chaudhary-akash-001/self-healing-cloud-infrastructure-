# System Architecture

## 1. Overview

Self-Healing Cloud Infrastructure is an event-driven cloud monitoring and recovery framework built using Python, Amazon Web Services, and Terraform.

It monitors infrastructure health, processes CloudWatch alarms, and evaluates recovery actions through AWS Lambda.

## 2. High-Level Architecture

```mermaid
flowchart TB
    subgraph MON["Monitoring Layer"]
        EC2["Amazon EC2"]
        CW["Amazon CloudWatch"]
        ALARM{"High CPU Alarm"}
        EC2 --> CW --> ALARM
    end

    subgraph EVENT["Event Processing"]
        SNS["Amazon SNS"]
        LAMBDA["AWS Lambda"]
        ALARM --> SNS --> LAMBDA
    end

    subgraph RECOVERY["Recovery Management"]
        ENGINE["Python Recovery Logic"]
        VERIFY["Recovery Verification"]
        LAMBDA --> ENGINE --> VERIFY
    end

    subgraph SECURITY["Security and Observability"]
        IAM["AWS IAM"]
        KMS["AWS KMS"]
        LOGS["CloudWatch Logs"]
        DASH["CloudWatch Dashboard"]
        IAM -.-> LAMBDA
        KMS -.-> SNS
        LAMBDA --> LOGS
        CW --> DASH
    end

    TF["Terraform Infrastructure as Code"]
    TF -.-> EC2
    TF -.-> CW
    TF -.-> SNS
    TF -.-> LAMBDA
```

## 3. Recovery Workflow

1. EC2 provides infrastructure metrics.
2. CloudWatch monitors CPU utilization.
3. A CloudWatch alarm detects threshold violations.
4. SNS delivers the alarm notification.
5. AWS Lambda processes the notification.
6. Recovery logic evaluates the event.
7. Recovery verification evaluates the resulting status.
8. Execution information is recorded in CloudWatch Logs.

## 4. AWS Component Responsibilities

| Component | Responsibility |
|---|---|
| EC2 | Hosts the cloud monitoring infrastructure |
| CloudWatch | Collects metrics and evaluates alarms |
| SNS | Delivers alarm notifications |
| Lambda | Processes recovery events |
| IAM | Controls AWS permissions |
| KMS | Provides SNS encryption |
| CloudWatch Logs | Stores execution records |
| Terraform | Manages infrastructure resources |

## 5. Recovery Safety

Automatic EC2 reboot is disabled by default.

The current configuration uses a safe recovery mode to evaluate recovery decisions without automatically rebooting the EC2 instance.

## 6. Infrastructure Management

Terraform defines the AWS infrastructure through version-controlled configuration files.

This supports repeatable infrastructure provisioning and management.

## 7. Testing and Reliability

The project includes automated tests for monitoring, alert handling, recovery decisions, and Lambda event processing.

Local validation results:

- 17 automated tests passed.
- 98.91% previously measured test coverage.
- Ruff linting and formatting checks passed.
- Bandit security scanning reported no issues.
- pip-audit reported no known dependency vulnerabilities.

## 8. Future Improvements

- Additional infrastructure health metrics.
- Expanded recovery strategies with safety controls.
- End-to-end AWS integration tests.
- Improved operational dashboards.
- Infrastructure drift detection.
