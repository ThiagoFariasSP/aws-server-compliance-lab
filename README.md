# AWS Server Compliance Lab

A conceptual Site Reliability Engineering (SRE) project that simulates infrastructure provisioning, configuration management, compliance auditing, drift detection, and remediation workflows using AWS, Terraform, Chef, Python, and Git.

## Scenario

A company operates multiple AWS application servers and requires all environments to comply with a predefined operational baseline.

Every server must have:

- NGINX installed
- NTP configured
- sre-admin user created
- /app/logs directory available
- Application version 2.5.0 or higher

The goal is to automatically identify configuration drift, detect non-compliant systems, and generate remediation plans.

## Architecture

```text
Terraform
    |
    V
AWS Infrastructure
├── VPC
├── EC2 App01
├── EC2 App02
└── EC2 App03

Chef
    |
    V
Baseline Configuration
├── NGINX
├── NTP
├── sre-admin
├── /app/logs
└── Application Version

Python
    |
    V
Compliance Workflow
├── Compliance Check
├── Compliance Analysis
├── Drift Detection
└── Remediation Plan
```

## Technologies

- AWS (Conceptual)
- Terraform
- Chef
- Python
- Git
- GitHub

## Project Structure

```text
aws-server-compliance-lab/
│
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
│
├── chef/
│   └── cookbooks/
│       └── baseline/
│           └── default.rb
│
├── python/
│   ├── compliance_check.py
│   ├── analyze_compliance.py
│   ├── drift_detection.py
│   └── remediate_server.py
│
├── reports/
│
└── README.md
```

## Workflow

### Step 1 - Infrastructure Provisioning

Terraform provisions the conceptual AWS infrastructure.

### Step 2 - Configuration Management

Chef applies a standard server baseline:

- Install NGINX
- Configure NTP
- Create sre-admin user
- Create /app/logs
- Deploy application version

### Step 3 - Compliance Validation

Python validates every server against the expected baseline.

### Step 4 - Compliance Analysis

Non-compliant servers are identified and reported.

### Step 5 - Drift Detection

The current server configuration is compared against the expected baseline.

### Step 6 - Remediation

A remediation plan is generated for every server that does not comply with company standards.

## Example Compliance Report

```json
{
  "server": "app01",
  "nginx": true,
  "ntp": true,
  "sre_admin": true,
  "logs_directory": true,
  "app_version": "2.5.0",
  "compliant": true
}
```

## Skills Demonstrated

- Infrastructure as Code (Terraform)
- Configuration Management (Chef)
- Compliance Automation
- Configuration Drift Detection
- Remediation Planning
- AWS Fundamentals
- Python Automation
- Git Version Control
- Site Reliability Engineering (SRE)

## Learning Outcomes

This project demonstrates a complete compliance lifecycle:

```text
Provision
    ↓
Configure
    ↓
Audit
    ↓
Analyze
    ↓
Detect Drift
    ↓
Remediate
```

## Disclaimer

This project is a conceptual learning lab and does not require a live AWS environment.