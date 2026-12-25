# Self-Healing Cloud Infrastructure

[![CI](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions/workflows/tests.yml/badge.svg)](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![Terraform](https://img.shields.io/badge/Terraform-Infrastructure%20as%20Code-7B42BC)
![Tests](https://img.shields.io/badge/Tests-17%20passed-brightgreen)
![Recovery](https://img.shields.io/badge/Recovery-Dry%20Run%20by%20Default-success)

An automated cloud infrastructure monitoring and recovery project built with **AWS, Python, Terraform, and Amazon CloudWatch**.

The project demonstrates how cloud infrastructure can be monitored, how abnormal conditions can trigger automated event-driven workflows, and how recovery decisions can be evaluated with safety controls.

---

## 1. Project Overview

Cloud infrastructure needs continuous monitoring to detect performance problems and service interruptions.

This project demonstrates a self-healing architecture that:

- Monitors infrastructure health and resource utilization.
- Detects high CPU utilization through Amazon CloudWatch.
- Uses CloudWatch alarms and Amazon SNS to trigger an AWS Lambda function.
- Evaluates recovery actions through a Python recovery handler.
- Uses IAM permissions to control access to AWS resources.
- Records monitoring and recovery activity for troubleshooting.

**Important safety behavior:** Automatic EC2 reboot is disabled by default. The recovery workflow uses a safe configuration unless explicitly changed.

## 2. Architecture

```mermaid
flowchart TD
    EC2["Amazon EC2 Instance"]
    CW["Amazon CloudWatch"]
    ALARM["High CPU Alarm"]
    SNS["Amazon SNS"]
    LAMBDA["AWS Lambda Recovery Handler"]
    DECISION["Recovery Decision Engine"]
    IAM["IAM Permissions"]
    LOGS["Amazon CloudWatch Logs"]

    EC2 --> CW
    CW --> ALARM
    ALARM --> SNS
    SNS --> LAMBDA
    LAMBDA --> DECISION
    IAM -.-> LAMBDA
    LAMBDA --> LOGS
    DECISION --> LOGS
```

The local Python monitoring application is a separate component that checks system resource usage and records health information.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Monitoring and recovery logic |
| Amazon EC2 | Cloud compute infrastructure |
| Amazon CloudWatch | Metrics, alarms, and monitoring |
| Amazon SNS | Event notifications |
| AWS Lambda | Event-driven recovery handler |
| AWS IAM | Access control and permissions |
| AWS KMS | Encryption key management |
| Terraform | Infrastructure as Code |
| Pytest | Automated testing |
| Ruff | Python linting and formatting |
| Bandit | Python security analysis |
| pip-audit | Dependency vulnerability checks |
| Git and GitHub | Version control and collaboration |
| GitHub Actions | Continuous integration |

## 4. Key Features

### Infrastructure Monitoring
- CPU, memory, and disk usage monitoring.
- Configurable warning thresholds.
- Health status evaluation.
- Logging for monitoring activity.

### Event-Driven Recovery
- CloudWatch alarm integration.
- SNS notification workflow.
- AWS Lambda recovery handler.
- Recovery decision evaluation.

### Security
- IAM-based permissions.
- Encrypted SNS configuration.
- Recovery safety controls.
- Automatic reboot disabled by default.

### Infrastructure as Code
- Terraform-managed AWS resources.
- Reusable infrastructure configuration.
- Version-controlled infrastructure definitions.

### Automated Quality Checks
- Pytest unit tests.
- Ruff linting.
- Ruff formatting checks.
- Bandit security scanning.
- Dependency auditing.
- GitHub Actions CI workflow.

## 5. Project Structure

```text
self-healing-cloud-infrastructure-/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── docs/
│   └── architecture.md
│
├── lambda/
│   └── recovery_handler/
│       ├── function.zip
│       └── lambda_function.py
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
│   ├── .terraform.lock.hcl
│   ├── dashboard.tf
│   ├── lambda.tf
│   ├── main.tf
│   └── monitoring.tf
│
├── tests/
│   ├── test_alerts.py
│   ├── test_lambda_handler.py
│   ├── test_recovery.py
│   ├── test_recovery_verification.py
│   └── test_system_monitor.py
│
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

Terraform state files and local environment files should remain excluded from Git.

## 6. Recovery Safety Configuration

The Lambda recovery handler uses an environment variable to control automatic reboot behavior.

```python
ENABLE_AUTO_REBOOT = os.environ.get("ENABLE_AUTO_REBOOT", "false").lower() == "true"
```

Current AWS Lambda configuration:

```text
ENABLE_AUTO_REBOOT=false
```

This keeps automatic reboot disabled by default and prevents unintended infrastructure changes during testing.

## 7. Testing and Code Quality

The project has been validated with the following local checks:

| Check | Result |
|---|---|
| Pytest | 17 tests passed |
| Test coverage | 98.91% |
| Ruff lint | Passed |
| Ruff formatting | Passed |
| Bandit | No issues identified |
| Project dependency audit | No known vulnerabilities reported |
| Git working tree | Clean at last verification |

### Run Tests

```bash
pytest -v
```

### Run Tests with Coverage

```bash
pytest --cov=src --cov-report=term-missing
```

### Run Ruff

```bash
ruff check .
ruff format --check .
```

### Run Bandit

```bash
bandit -r src/ lambda/ -ll
```

### Audit Project Dependencies

```bash
pip-audit -r requirements.txt
```

## 8. GitHub Actions CI

The repository includes a GitHub Actions workflow at:

```text
.github/workflows/tests.yml
```

The workflow automatically runs quality checks when changes are pushed or pull requests are opened.

It checks:

- Python dependencies.
- Ruff linting.
- Ruff formatting.
- Bandit security analysis.
- Pytest and test coverage.

[View GitHub Actions](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions)

## 9. AWS Infrastructure

The Terraform configuration manages the project's AWS infrastructure, including:

- EC2 monitoring infrastructure.
- CloudWatch alarms and dashboard.
- SNS notifications.
- AWS Lambda recovery handler.
- IAM execution permissions.
- KMS encryption configuration.
- CloudWatch logging.

Architecture documentation:

[View Architecture Documentation](docs/architecture.md)

## 10. Local Setup

### Requirements

- Ubuntu or another Linux distribution.
- Python 3.10 or later.
- Git.
- AWS CLI and Terraform if working with AWS infrastructure.

### Clone the Repository

```bash
git clone https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-.git

cd self-healing-cloud-infrastructure-
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Tests

```bash
pytest -v
```

### Run the Local Monitoring Application

```bash
python -m src.monitoring.system_monitor
```

Stop the local monitoring process with `Ctrl + C`.

## 11. AWS Cost and Safety

AWS resources may incur charges even when the EC2 instance is stopped.

Current project safety practices:

- EC2 compute instance is stopped when not in use.
- Automatic EC2 reboot is disabled.
- Terraform state and backup files are not intended for public Git commits.
- CloudWatch log retention is configured.
- Infrastructure changes should be reviewed before applying Terraform.

**Cost warning:** EBS storage, KMS keys, CloudWatch logs, and other retained AWS resources may still incur charges. Review the AWS Billing Dashboard before and after using the infrastructure.

Do not run `terraform apply` unless you have reviewed the plan and intentionally approved the resulting AWS changes.

## 12. Future Improvements

Potential future development:

- Add additional CloudWatch metrics and alarms.
- Introduce more recovery strategies with explicit safety checks.
- Add integration and end-to-end AWS tests.
- Improve monitoring dashboards.
- Add infrastructure drift detection.
- Expand operational documentation.

## 13. Release

**Current release:** `v1.0.0`

[View Release v1.0.0](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/releases/tag/v1.0.0)

## 14. Author

**Akash Chaudhary**

Cloud Engineering | AWS | Terraform | Python | DevOps

[GitHub Repository](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-)
