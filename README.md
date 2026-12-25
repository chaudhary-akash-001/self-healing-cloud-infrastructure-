
# Self-Healing Cloud Infrastructure

**Automated Monitoring | Event-Driven Recovery | AWS | Terraform | Python**

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws" />
  <img src="https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Tests-17%20Passing-success" />
  <img src="https://img.shields.io/badge/Recovery-Dry--Run-yellow" />
</p>

---

## 1. Project Overview

Self-Healing Cloud Infrastructure is an AWS-based infrastructure monitoring and recovery framework designed to detect infrastructure health issues, process monitoring alerts, and evaluate appropriate recovery actions.

The project combines Python, Amazon EC2, Amazon CloudWatch, Amazon SNS, AWS Lambda, IAM, and Terraform to demonstrate event-driven cloud monitoring and serverless recovery automation.

The recovery workflow currently operates in **safe dry-run mode**. Recovery decisions and EC2 reboot permissions can be tested without executing an actual instance reboot.

### Project Goals

- Monitor infrastructure health and resource utilization.
- Detect abnormal CPU utilization using CloudWatch alarms.
- Process infrastructure alerts through SNS and Lambda.
- Evaluate recovery decisions programmatically.
- Verify EC2 recovery permissions.
- Maintain structured execution and recovery logs.
- Provision infrastructure using Terraform.
- Apply security-conscious infrastructure configuration.

---

## 2. Cloud Architecture

The project follows an event-driven architecture.

### Architecture Diagram

```mermaid
flowchart TB
    EC2["Amazon EC2"]
    CW["Amazon CloudWatch"]
    SNS["Amazon SNS"]
    LAMBDA["AWS Lambda"]
    IAM["AWS IAM"]
    DECISION["Recovery Decision Engine"]
    LOGS["CloudWatch Logs"]

    EC2 --> CW
    CW -->|"High CPU Alarm"| SNS
    SNS -->|"Notification"| LAMBDA
    IAM -.->|"Execution Permissions"| LAMBDA
    LAMBDA --> DECISION
    DECISION -->|"Permission Dry Run"| EC2
    DECISION --> LOGS
```

### Architecture Components

| Service | Responsibility |
|---|---|
| Amazon EC2 | Provides cloud compute infrastructure |
| Python | Implements monitoring and recovery logic |
| CloudWatch | Monitors metrics and evaluates alarms |
| Amazon SNS | Distributes alarm notifications |
| AWS Lambda | Processes notifications and coordinates recovery |
| AWS IAM | Controls access to AWS resources |
| CloudWatch Logs | Stores execution and recovery records |
| Terraform | Provisions and manages AWS infrastructure |

### End-to-End Workflow

1. **Monitoring:** Python monitoring code evaluates CPU, memory, and disk utilization.
2. **Metric evaluation:** CloudWatch evaluates EC2 CPU utilization.
3. **Alarm detection:** CloudWatch changes alarm state when configured conditions are met.
4. **Notification:** SNS distributes the alarm notification.
5. **Lambda processing:** Lambda receives and processes the notification.
6. **Recovery analysis:** The recovery handler evaluates whether recovery is recommended.
7. **Permission verification:** EC2 reboot permission is checked using AWS API dry-run functionality.
8. **Logging:** Execution results are recorded in CloudWatch Logs.
9. **Safety:** Actual EC2 reboot execution remains disabled.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Monitoring and recovery logic |
| AWS EC2 | Cloud compute |
| Amazon CloudWatch | Monitoring and alarms |
| Amazon SNS | Event notifications |
| AWS Lambda | Serverless automation |
| AWS IAM | Access management |
| Terraform | Infrastructure as Code |
| AWS CLI | AWS resource management |
| Git | Version control |
| GitHub | Source code hosting |
| Ubuntu Linux | Development environment |
| Pytest | Automated testing |
| Ruff | Linting and formatting |
| Bandit | Python security analysis |
| pip-audit | Dependency vulnerability auditing |

---

## 4. Key Features

### Infrastructure Monitoring
- CPU utilization monitoring.
- RAM utilization monitoring.
- Disk utilization monitoring.
- Configurable health thresholds.
- Structured monitoring logs.

### Event-Driven Automation
- CloudWatch alarm integration.
- SNS notification processing.
- Lambda-based event handling.
- Automated alarm evaluation.

### Recovery Management
- Recovery decision engine.
- Recovery recommendations.
- EC2 permission verification.
- Recovery status tracking.
- Safe dry-run execution.

### Security and Reliability
- IAM-controlled permissions.
- Resource-specific recovery permissions.
- Encrypted infrastructure resources.
- IMDSv2 requirement for EC2.
- Actual reboot execution disabled.
- CloudWatch execution logging.

### Infrastructure as Code
- Terraform-managed AWS resources.
- Repeatable infrastructure configuration.
- Version-controlled infrastructure code.
- Terraform validation and planning.

---

## 5. Project Structure

```text
self-healing-cloud-infrastructure/
│
├── .github/
│
├── docs/
│   └── architecture.md
│
├── lambda/
│   └── recovery_handler/
│       ├── lambda_function.py
│       └── function.zip
│
├── scripts/
│
├── src/
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── alerts.py
│   │   └── system_monitor.py
│   │
│   └── recovery/
│       ├── __init__.py
│       ├── auto_recovery.py
│       └── recovery_verification.py
│
├── terraform/
│   ├── main.tf
│   ├── lambda.tf
│   ├── monitoring.tf
│   └── dashboard.tf
│
├── tests/
│   ├── test_alerts.py
│   ├── test_lambda_handler.py
│   ├── test_recovery.py
│   ├── test_recovery_verification.py
│   └── test_system_monitor.py
│
├── logs/
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

---

## 6. Recovery Safety Configuration

The recovery handler uses an environment variable to control automatic reboot execution.

```python
ENABLE_AUTO_REBOOT = os.environ.get("ENABLE_AUTO_REBOOT", "false").lower() == "true"

Current AWS Lambda configuration:

```text
ENABLE_AUTO_REBOOT=false
```

This ensures:

- Recovery decisions can be evaluated safely.
- EC2 permissions can be verified.
- Actual reboot operations remain disabled.
- Recovery execution can be monitored.

**Important:** Unit tests can validate the enabled code path without performing a real EC2 reboot. Actual recovery execution is not claimed as a completed live demonstration.

---

## 7. Monitoring Dashboard

The project includes an Amazon CloudWatch dashboard:

`Self-Healing-Cloud-Infrastructure`

Dashboard visibility includes:

- EC2 CPU utilization.
- High CPU alarm status.
- Lambda invocations.
- Lambda errors.
- Lambda execution duration.

[Open CloudWatch Dashboard](https://ap-southeast-2.console.aws.amazon.com/cloudwatch/home?region=ap-southeast-2#dashboards:name=Self-Healing-Cloud-Infrastructure)

Access requires authorization to the AWS account hosting the dashboard.

---

## 8. Testing and Validation

The project uses automated Python tests and static analysis tools.

### Verified Results

| Validation | Result |
|---|---|
| Python unit tests | 17 passed |
| Ruff lint | Passed |
| Ruff formatting | Passed |
| Bandit security scan | 0 issues identified |
| Project dependency audit | No known vulnerabilities |
| Git working tree | Clean |
| Terraform plan | No changes at last verification |

### Run Tests

```bash
pytest -v
```

### Run Code Quality Checks

```bash
ruff check .
ruff format --check .
```

### Run Security Analysis

```bash
bandit -r src/ lambda/ -ll
```

### Audit Project Dependencies

```bash
pip-audit -r requirements.txt
```

The dependency audit covers packages declared in `requirements.txt`; it does not certify every package installed in the development environment.

---

## 9. Deployment Guide

### Prerequisites

- Ubuntu Linux
- Python 3
- Git
- AWS CLI
- Terraform
- AWS account with appropriate permissions

### Step 1: Clone Repository

```bash
git clone https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-.git

cd self-healing-cloud-infrastructure-
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure AWS CLI

```bash
aws configure
```

Use an appropriately restricted AWS identity. Never commit AWS credentials or private keys.

### Step 5: Initialize Terraform

```bash
terraform -chdir=terraform init
```

### Step 6: Validate Terraform

```bash
terraform -chdir=terraform validate
```

### Step 7: Review Infrastructure Changes

```bash
terraform -chdir=terraform plan
```

### Step 8: Deploy Infrastructure

```bash
terraform -chdir=terraform apply
```

Review the proposed changes and AWS costs before approving deployment.

**Cost warning:** AWS resources can incur charges even when EC2 is stopped. Review resource pricing and your AWS billing dashboard before deploying.

---

## 10. AWS Cost and Operational Safety

The project uses a cost-conscious demonstration approach.

- The EC2 instance is intentionally stopped when not needed.
- Automatic reboot execution remains disabled.
- Existing Terraform-managed resources are preserved.
- AWS infrastructure changes are reviewed before deployment.
- CloudWatch log retention is configured to limit indefinite log storage.

Stopping EC2 does not eliminate all AWS costs. Attached storage, KMS, logging, and other resources may still incur charges.

---

## 11. Future Enhancements

- Expanded infrastructure health monitoring.
- Additional CloudWatch alarms.
- Improved recovery verification.
- Advanced anomaly detection.
- Recovery notifications and reporting.
- CI/CD integration using GitHub Actions.
- More comprehensive integration testing.
- Improved operational observability.

---

## 12. System Architecture Documentation

The detailed architecture and service responsibilities are documented separately.

**[View System Architecture](docs/architecture.md)**

---

## 13. Author

**Akash Chaudhary**

Aspiring Cloud Engineer

Technical Interests: AWS | Cloud Computing | Infrastructure Automation | DevOps | Python | Terraform

---

<p align="center">
  <b>Building reliable, observable, and resilient cloud infrastructure.</b>
</p>
