# Self-Healing Cloud Infrastructure

\<p align="center">   \<strong>Automated Cloud Monitoring · Event-Driven Recovery · Infrastructure as Code\</strong> \</p>

\<p align="center">   \<a href="[https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions/workflows/tests.yml](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions/workflows/tests.yml)">     \<img src="[https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions/workflows/tests.yml/badge.svg](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions/workflows/tests.yml/badge.svg)" alt="CI Status">   \</a>   \<img src="[https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python\&logoColor=white)" alt="Python">   \<img src="[https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws&logoColor=white](https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws\&logoColor=white)" alt="AWS">   \<img src="[https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform&logoColor=white](https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform\&logoColor=white)" alt="Terraform">   \<img src="[https://img.shields.io/badge/Tests-17%20Passed-brightgreen](https://img.shields.io/badge/Tests-17%20Passed-brightgreen)" alt="Tests">\</p>

---

## Overview

**Self-Healing Cloud Infrastructure** is a cloud engineering project that demonstrates automated infrastructure monitoring and event-driven recovery using Amazon Web Services, Python, and Terraform.

The system monitors infrastructure health, detects abnormal resource utilization, and uses AWS event-driven services to process recovery decisions.

The project combines monitoring, automation, infrastructure as code, security controls, and automated testing into one practical cloud engineering implementation.

### Project Highlights

| Area                   | Implementation       |
| ---------------------- | -------------------- |
| Cloud Platform         | Amazon Web Services  |
| Compute                | Amazon EC2           |
| Monitoring             | Amazon CloudWatch    |
| Notifications          | Amazon SNS           |
| Automation             | AWS Lambda           |
| Infrastructure as Code | Terraform            |
| Programming            | Python               |
| Testing                | Pytest               |
| CI/CD                  | GitHub Actions       |
| Security Analysis      | Bandit and pip-audit |

---

## Architecture

The architecture is organized into four logical layers to make the monitoring and recovery workflow easier to understand.

```mermaid
   flowchart TB
    subgraph AWS["AWS CLOUD ENVIRONMENT"]
        direction TB

        subgraph MON["01 | MONITORING"]
            EC2["Amazon EC2"]
            CW["Amazon CloudWatch<br/>Metrics"]
            ALARM{"High CPU<br/>Alarm"}
            EC2 --> CW --> ALARM
        end

        subgraph EVENT["02 | EVENT PROCESSING"]
            SNS["Amazon SNS<br/>Encrypted Topic"]
            LAMBDA["AWS Lambda<br/>Recovery Handler"]
            ALARM --> SNS
            SNS --> LAMBDA
        end

        subgraph RECOVERY["03 | RECOVERY LOGIC"]
            ENGINE["Python Recovery<br/>Decision Engine"]
            SAFETY{"Automatic Reboot<br/>Enabled?"}
            VERIFY["Recovery<br/>Verification"]
            LAMBDA --> ENGINE
            ENGINE --> SAFETY
            SAFETY -->|Disabled by default| VERIFY
            SAFETY -.->|If explicitly enabled| EC2
        end

        subgraph OBS["04 | SECURITY & OBSERVABILITY"]
            IAM["AWS IAM<br/>Execution Role"]
            KMS["AWS KMS<br/>SNS Encryption"]
            DASH["CloudWatch<br/>Dashboard"]
            LOGS["CloudWatch<br/>Logs"]
            IAM -.-> LAMBDA
            KMS -.-> SNS
            CW --> DASH
            LAMBDA --> LOGS
            ENGINE --> LOGS
        end

    style AWS fill:#f8fafc,stroke:#64748b,stroke-width:2px
    style MON fill:#e0f2fe,stroke:#0284c7
    style EVENT fill:#ede9fe,stroke:#7c3aed
    style RECOVERY fill:#dcfce7,stroke:#16a34a
    style OBS fill:#fef3c7,stroke:#d97706
        end

        subgraph L4["04 — SECURITY AND LOGGING"]
            IAM["AWS IAM<br/>Permissions"]
            KMS["AWS KMS<br/>Encryption"]
            LOGS["Amazon CloudWatch<br/>Logs"]
            DASH["CloudWatch<br/>Dashboard"]
            IAM -.-> LAMBDA
            KMS -.-> SNS
            LAMBDA --> LOGS
            ENGINE --> LOGS
            CW --> DASH
        end
    end

    style CLOUD fill:#f8fafc,stroke:#64748b,stroke-width:2px
    style L1 fill:#e0f2fe,stroke:#0284c7,stroke-width:1px
    style L2 fill:#ede9fe,stroke:#7c3aed,stroke-width:1px
    style L3 fill:#dcfce7,stroke:#16a34a,stroke-width:1px
    style L4 fill:#fef3c7,stroke:#d97706,stroke-width:1px
```

### Architecture Workflow

1. **Monitoring:** EC2 infrastructure metrics are collected by Amazon CloudWatch.
2. **Detection:** A CloudWatch alarm evaluates CPU utilization.
3. **Notification:** Amazon SNS delivers the alarm notification.
4. **Processing:** AWS Lambda receives the event and invokes the recovery handler.
5. **Decision:** The Python recovery engine evaluates the recovery decision.
6. **Verification:** Recovery verification logic evaluates the resulting health status.
7. **Observability:** CloudWatch Logs records relevant execution information.

**Safety control:** Automatic EC2 reboot is disabled in the current configuration. The architecture's optional reboot path must not be interpreted as an active automatic recovery action.

---

## Core Features

### 01. Infrastructure Monitoring

- CPU utilization monitoring.
- Memory utilization monitoring.
- Disk utilization monitoring.
- Configurable resource thresholds.
- Health status evaluation.
- Monitoring activity logging.

### 02. Event-Driven Automation

- CloudWatch alarm integration.
- SNS notification workflow.
- Lambda-based event processing.
- Python recovery decision handling.

### 03. Recovery Management

- Recovery recommendation logic.
- Recovery status evaluation.
- Recovery success and failure verification.
- Safe default configuration.

### 04. Infrastructure as Code

- Terraform-managed AWS resources.
- Version-controlled infrastructure configuration.
- Cloud monitoring and dashboard configuration.
- Lambda and notification infrastructure.

### 05. Security and Reliability

- IAM-based execution permissions.
- KMS encryption configuration.
- Automatic reboot disabled by default.
- Automated code quality checks.
- Dependency vulnerability auditing.

---

## Technology Stack

| Category                | Technologies       |
| ----------------------- | ------------------ |
| Cloud                   | AWS                |
| Compute                 | Amazon EC2         |
| Monitoring              | Amazon CloudWatch  |
| Notifications           | Amazon SNS         |
| Serverless              | AWS Lambda         |
| Security                | AWS IAM, AWS KMS   |
| IaC                     | Terraform          |
| Programming             | Python             |
| System Monitoring       | psutil             |
| Testing                 | Pytest, pytest-cov |
| Code Quality            | Ruff               |
| Security Scanning       | Bandit             |
| Dependency Auditing     | pip-audit          |
| CI                      | GitHub Actions     |
| Version Control         | Git, GitHub        |
| Development Environment | Ubuntu Linux       |

---

## Repository Structure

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

### Important Modules

| File                       | Responsibility                             |
| -------------------------- | ------------------------------------------ |
| `system_monitor.py`        | Monitors local system resource utilization |
| `alerts.py`                | Handles monitoring alert logic             |
| `auto_recovery.py`         | Evaluates recovery recommendations         |
| `recovery_verification.py` | Verifies recovery outcomes                 |
| `lambda_function.py`       | Processes AWS Lambda recovery events       |
| `terraform/`               | Defines AWS infrastructure                 |
| `tests/`                   | Contains automated unit tests              |

---

## Testing and Code Quality

The project has been tested locally with the following results:

| Validation               | Result                            |
| ------------------------ | --------------------------------- |
| Automated tests          | 17 passed                         |
| Test coverage            | 98.91%                            |
| Ruff linting             | Passed                            |
| Ruff formatting          | Passed                            |
| Bandit security scan     | No issues identified              |
| Project dependency audit | No known vulnerabilities reported |

### Run the Tests

```bash
pytest -v
```

### Generate Coverage Report

```bash
pytest --cov=src --cov-report=term-missing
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

### Audit Dependencies

```bash
pip-audit -r requirements.txt
```

---

## Continuous Integration

GitHub Actions is configured to automate project validation.

**Workflow location:**

`.github/workflows/tests.yml`

The workflow performs:

- Dependency installation.
- Python linting.
- Formatting validation.
- Security scanning.
- Automated testing with coverage requirements.

**View CI runs:** [GitHub Actions](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions)

---

## Local Installation and Execution

### Prerequisites

- Ubuntu or another Linux distribution.
- Python 3.10 or later.
- Git.
- AWS CLI and Terraform for AWS infrastructure operations.

### 1. Clone the Repository

```bash
git clone https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-.git

cd self-healing-cloud-infrastructure-
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Automated Tests

```bash
pytest -v
```

### 5. Start Local Monitoring

```bash
python -m src.monitoring.system_monitor
```

Stop monitoring with `Ctrl + C`.

---

## AWS Infrastructure Deployment

The Terraform configuration is located in the `terraform/` directory.

Infrastructure operations require:

- An appropriately configured AWS account.
- AWS CLI credentials with the required permissions.
- Terraform installed locally.
- Review of the existing Terraform state and infrastructure.

Basic inspection commands:

```bash
cd terraform

terraform init

terraform validate

terraform plan
```

**Important:** Review the Terraform plan carefully before considering any infrastructure changes. Do not run `terraform apply` without explicitly reviewing and approving the proposed AWS resources and costs.

---

## Security and Cost Considerations

Cloud infrastructure can generate charges even when compute resources are stopped.

This project follows several safety practices:

- Automatic EC2 reboot is disabled by default.
- Terraform state files are excluded from Git.
- Local credentials and private keys should never be committed.
- IAM permissions are used to control service access.
- CloudWatch log retention is configured.
- AWS resources should be reviewed regularly for unnecessary costs.

**Current operating status:** The EC2 compute instance is stopped when not in use. Retained storage, encryption keys, and monitoring resources may still incur charges.

---

## Documentation

- [Architecture Documentation](docs/architecture.md)
- [GitHub Actions](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/actions)
- [Release v1.0.0](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/releases/tag/v1.0.0)

---

## Future Improvements

- Extend monitoring to additional infrastructure metrics.
- Introduce additional recovery strategies with explicit safety controls.
- Add end-to-end AWS integration tests.
- Improve operational dashboards.
- Implement infrastructure drift detection.
- Expand recovery reporting and observability.

---

## Release Information

**Current release:** `v1.0.0`

[View Release Notes](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-/releases/tag/v1.0.0)

---

## Author

**Akash Chaudhary**

Cloud Engineering | AWS | Terraform | Python | DevOps

[GitHub Profile](https://github.com/chaudhary-akash-001)

[Project Repository](https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-)

---

\<p align="center">   \<strong>Built to demonstrate practical Cloud Engineering, Infrastructure Automation, and Reliability Engineering.\</strong> \</p>
