# ☁️ Self-Healing Cloud Infrastructure

### Automated Infrastructure Monitoring | Intelligent Recovery | AWS | Terraform | Python

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws" />
  <img src="https://img.shields.io/badge/Terraform-Infrastructure%20as%20Code-7B42BC?logo=terraform" />
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
  <img src="https://img.shields.io/badge/Recovery-Dry--Run-yellow" />
</p>

---

## 📌 Project Overview

**Self-Healing Cloud Infrastructure** is an AWS-based infrastructure monitoring and automated recovery framework designed to detect infrastructure health issues, process monitoring alerts, and evaluate appropriate recovery actions.

The project combines Python-based monitoring, Amazon CloudWatch, Amazon SNS, AWS Lambda, and Terraform to demonstrate how cloud infrastructure can become more reliable through event-driven monitoring and serverless recovery workflows.

Instead of relying entirely on manual intervention, the system automatically processes infrastructure alerts and determines whether recovery action is recommended.

Currently, the recovery mechanism operates in **safe dry-run mode**, allowing recovery decisions and permissions to be validated without performing an actual EC2 reboot.

## 🎯 Project Objectives

- Monitor infrastructure health and resource utilization.
- Detect abnormal CPU utilization through CloudWatch alarms.
- Automatically distribute monitoring events using SNS.
- Process infrastructure alerts through AWS Lambda.
- Evaluate recovery decisions programmatically.
- Verify EC2 recovery permissions.
- Maintain structured recovery execution logs.
- Provision and manage infrastructure using Terraform.

---

## 🏗️ Project Architecture

The architecture follows an **event-driven, serverless recovery model**.

### High-Level Architecture

```mermaid
flowchart TB

    subgraph INFRA["AWS Infrastructure"]
        EC2["Amazon EC2 Instance"]
        CW["Amazon CloudWatch"]
        SNS["Amazon SNS Topic"]
        LAMBDA["AWS Lambda Recovery Handler"]
        IAM["AWS IAM Role"]
        CWLOG["CloudWatch Logs"]
    end

    subgraph MONITOR["Monitoring Layer"]
        PY["Python System Monitor"]
        HEALTH["CPU / RAM / Disk Checks"]
    end

    PY --> HEALTH
    HEALTH --> EC2

    EC2 --> CW
    CW -->|"High CPU Alarm"| SNS

    SNS -->|"Alarm Notification"| LAMBDA

    IAM -.->|"Execution Permissions"| LAMBDA

    LAMBDA -->|"Recovery Analysis"| DECISION["Recovery Decision Engine"]

    DECISION -->|"Permission Validation"| EC2

    DECISION -->|"Execution Results"| CWLOG

    CWLOG --> RESULT["Recovery Status and Audit Logs"]

    style EC2 fill:#f9a825,color:#000
    style CW fill:#ff9900,color:#000
    style SNS fill:#ff9900,color:#000
    style LAMBDA fill:#ff9900,color:#000
    style DECISION fill:#1976d2,color:#fff
    style RESULT fill:#2e7d32,color:#fff
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Amazon EC2 | Provides the monitored cloud infrastructure. |
| Python Monitoring | Performs CPU, RAM, and disk health checks. |
| Amazon CloudWatch | Collects metrics and evaluates alarm conditions. |
| Amazon SNS | Distributes alarm notifications. |
| AWS Lambda | Processes incoming notifications and coordinates recovery analysis. |
| AWS IAM | Controls permissions for recovery operations. |
| CloudWatch Logs | Stores Lambda execution and recovery records. |
| Terraform | Provisions and manages AWS resources. |

### 🔄 End-to-End Recovery Workflow

The recovery process follows these stages:

**1. Infrastructure Monitoring**

The Python monitoring application evaluates system health, including:

- CPU utilization
- Memory utilization
- Disk utilization

**2. Metric Evaluation**

Amazon CloudWatch evaluates EC2 CPU utilization against the configured threshold.

**3. Alarm Detection**

When CPU utilization exceeds the configured threshold for the required evaluation periods, CloudWatch transitions the alarm into the `ALARM` state.

**4. Event Distribution**

Amazon SNS receives the alarm notification and forwards it to the subscribed Lambda function.

**5. Serverless Recovery Processing**

AWS Lambda extracts the alarm name, state, and reason from the SNS notification.

**6. Recovery Decision**

The recovery handler invokes the Python recovery decision engine to determine whether recovery is recommended.

**7. Permission Verification**

Before considering a reboot, Lambda performs an EC2 reboot permission check using AWS API dry-run functionality.

**8. Recovery Logging**

The system records the recovery decision, instance identifier, execution status, and other relevant information in CloudWatch Logs.

**9. Recovery Safety**

Actual EC2 reboot execution remains disabled through the `ENABLE_AUTO_REBOOT` configuration.

---

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Monitoring and recovery logic |
| AWS EC2 | Cloud compute infrastructure |
| Amazon CloudWatch | Infrastructure monitoring and alarms |
| Amazon SNS | Event notification |
| AWS Lambda | Serverless recovery processing |
| AWS IAM | Identity and access management |
| Terraform | Infrastructure as Code |
| AWS CLI | AWS resource management |
| Git | Version control |
| GitHub | Source code management |
| Ubuntu Linux | Development environment |

---

## ✨ Key Features

### Infrastructure Monitoring
- CPU utilization monitoring.
- RAM utilization monitoring.
- Disk utilization monitoring.
- Configurable health thresholds.
- Structured monitoring logs.

### Event-Driven Automation
- CloudWatch alarm integration.
- SNS-based notification delivery.
- Serverless Lambda execution.
- Automated alarm processing.

### Recovery Management
- Recovery decision engine.
- Infrastructure issue investigation.
- Recovery recommendations.
- EC2 permission verification.
- Recovery status tracking.

### Security and Reliability
- IAM-controlled recovery permissions.
- Resource-specific EC2 reboot permissions.
- Safe dry-run recovery configuration.
- CloudWatch execution logs.

### Infrastructure as Code
- Terraform-managed infrastructure.
- Repeatable AWS deployments.
- Version-controlled configuration.
- Centralized infrastructure management.

---

## 📂 Project Structure

```text
self-healing-cloud-infrastructure/
│
├── src/
│   ├── monitoring/
│   │   ├── system_monitor.py
│   │   └── alerts.py
│   │
│   └── recovery/
│       ├── auto_recovery.py
│       └── recovery_verification.py
│
├── lambda/
│   └── recovery_handler/
│       ├── lambda_function.py
│       └── function.zip
│
├── terraform/
│   ├── main.tf
│   ├── lambda.tf
│   ├── monitoring.tf
│   └── dashboard.tf
│
├── docs/
│
├── logs/
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔐 Recovery Safety Configuration

The recovery handler currently operates in dry-run mode.

```python
ENABLE_AUTO_REBOOT = (
    os.environ.get("ENABLE_AUTO_REBOOT", "false").lower() == "true"
)
```

Current configuration:

```hcl
environment {
  variables = {
    RECOVERY_INSTANCE_ID = "YOUR_EC2_INSTANCE_ID"
    ENABLE_AUTO_REBOOT   = "false"
  }
}
```

This configuration ensures:

- Recovery decisions can be tested safely.
- EC2 reboot permissions can be verified.
- Actual reboot operations remain disabled.
- Recovery execution can be monitored through CloudWatch Logs.

**Note:** Enabling actual recovery operations requires additional testing, operational safeguards, and explicit configuration changes.

---

## 📊 Monitoring Dashboard

The project includes an Amazon CloudWatch dashboard named:

`Self-Healing-Cloud-Infrastructure`

The dashboard provides visibility into:

- EC2 CPU utilization.
- High CPU alarm status.
- Lambda invocations and errors.
- Lambda execution duration.

### Dashboard Access

[Open Self-Healing Cloud Infrastructure Dashboard](https://ap-southeast-2.console.aws.amazon.com/cloudwatch/home?region=ap-southeast-2#dashboards:name=Self-Healing-Cloud-Infrastructure)

*Access requires authorization to the AWS account hosting the dashboard.*

---

## 🧪 Testing and Validation

The recovery workflow has been tested using simulated CloudWatch alarm notifications.

### Verified Results

| Test | Result |
|---|---|
| SNS notification delivery | Successful |
| Lambda invocation | Successful |
| Alarm information processing | Successful |
| Recovery decision | `RECOVERY_RECOMMENDED` |
| EC2 reboot permission check | Successful |
| Dry-run protection | Enabled |
| CloudWatch execution logging | Successful |
| EC2 instance availability | Verified running |

### Example Recovery Log

```text
Received SNS alarm notification

Alarm: self-healing-high-cpu-alarm
State: ALARM

Recovery analysis started

Recovery decision: RECOVERY_RECOMMENDED

EC2 reboot permission verified.

Dry-run mode: actual EC2 reboot disabled.

Recovery status: RECOMMENDED
```

---

## 🚀 Deployment Guide

### Prerequisites

- Ubuntu Linux
- Python 3
- AWS CLI
- Terraform
- Git
- AWS account with appropriate permissions

### 1. Clone Repository

```bash
git clone https://github.com/chaudhary-akash-001/self-healing-cloud-infrastructure-.git

cd self-healing-cloud-infrastructure-
```

### 2. Configure AWS CLI

```bash
aws configure
```

### 3. Initialize Terraform

```bash
terraform -chdir=terraform init
```

### 4. Validate Configuration

```bash
terraform -chdir=terraform validate
```

### 5. Review Deployment Plan

```bash
terraform -chdir=terraform plan
```

### 6. Deploy Infrastructure

```bash
terraform -chdir=terraform apply
```

Review the proposed infrastructure changes before approving deployment.

---

## 🔮 Future Enhancements

- Automated recovery execution with configurable safety controls.
- Recovery verification using live EC2 health checks.
- Additional CloudWatch alarms for memory and disk utilization.
- Advanced anomaly detection.
- Recovery notification and reporting.
- Automated infrastructure testing.
- CI/CD integration using GitHub Actions.
- Expanded monitoring and operational dashboards.

---

## 👨‍💻 Author

**Akash Chaudhary**

Aspiring Cloud Engineer

**Technical Interests:** Cloud Computing | AWS | Infrastructure Automation | DevOps | Python | Terraform

---

<p align="center">
  <b>Building reliable, observable, and self-healing cloud infrastructure.</b>
</p>


---

## System Architecture

The complete system architecture, including the event-driven recovery workflow and AWS component responsibilities, is documented here:

**[View System Architecture](docs/architecture.md)**

The architecture uses Mermaid diagrams to illustrate how monitoring, CloudWatch alarms, SNS notifications, Lambda recovery processing, and IAM permissions work together.

