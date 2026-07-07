# Pulumi AWS Infrastructure (Python)

A production-oriented Infrastructure as Code (IaC) project built using **Pulumi**, **Python**, and **AWS**.

The purpose of this repository is to demonstrate how to build reusable, modular, and configurable cloud infrastructure using Pulumi Component Resources.

This project is designed as a learning resource for engineers who are new to Pulumi as well as a reusable foundation for real-world AWS infrastructure.

---

# Features

- Bootstrap project for Pulumi backend
- Modular Component Resource architecture
- Environment-based configuration
- Reusable networking components
- Production-style project structure
- Infrastructure managed using Python
- Multi-environment support
- Makefile based deployment

---

# Infrastructure

Current infrastructure includes:

- VPC
- Public Subnets
- Private Subnets
- Internet Gateway
- NAT Gateway
- Public Route Table
- Private Route Table
- Route Table Associations
- Elastic IP
- IAM Role
- IAM Instance Profile
- Security Group
- EC2 Instance

Future modules:

- RDS
- S3
- Application Load Balancer
- Auto Scaling Group
- EKS
- CloudFront
- WAF

---

# Project Structure

```
pulumi-ec2/

├── bootstrap/
├── infra/
├── docs/
├── Makefile
└── README.md

Life Cycle of Bootstrap
New AWS Account
        │
        ▼
Run Bootstrap
        │
        ▼
Create S3
        │
        ▼
Create KMS
        │
        ▼
Configure Pulumi Backend
        │
        ▼
Bootstrap Finished
        │
        ├───────────────┐
        │               │
        ▼               ▼
Developer 1        Developer 2
        │               │
        ▼               ▼
      infra/          infra/
        │               │
        ▼               ▼
Pulumi Preview    Pulumi Preview
        │               │
        └───────Uses────┘
                │
                ▼
      Shared S3 Backend
                │
                ▼
          Shared KMS Key

```

Detailed explanation of every folder is available inside:


# Documentation

Documentation is organized step by step.

| Document | Description |
|----------|-------------|
| 01-What-is-Pulumi.md | Learn Pulumi from scratch |
| 02-Pulumi-vs-Terraform.md | Compare Pulumi with Terraform |
| 03-Project-Architecture.md | Complete architecture of this project |
| 04-Project-Structure.md | Folder-by-folder explanation |
| 05-Bootstrap.md | Bootstrap project explanation |
| 06-Configuration.md | Configuration management |
| 07-Components.md | Component Resource explanation |
| 08-Deployment-Flow.md | Complete deployment flow |
| 09-State-Management.md | Pulumi state explained |
| 10-Commands.md | Frequently used commands |
| 11-Troubleshooting.md | Common issues and fixes |
| 12-Best-Practices.md | Production best practices |

---

# Quick Start

Clone the repository

```bash
git clone <repository-url>
```

Create Python virtual environment

```bash
python -m venv .venv
```

Activate virtual environment

Windows

```powershell
.venv\Scripts\Activate.ps1
```

Linux

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Bootstrap Pulumi backend

```bash
cd bootstrap
pulumi up
```

Deploy infrastructure

```bash
cd ..
make ENV=dev pulumi/deploy
```

Preview infrastructure

```bash
make ENV=dev pulumi/preview
```

Destroy infrastructure

```bash
make ENV=dev pulumi/destroy
```

---

# Technologies Used

- Pulumi
- Python
- AWS
- YAML
- Makefile

---

# Learning Goal

This repository is intentionally documented from the basics.

A developer with no prior Pulumi experience should be able to understand:

- What Pulumi is
- How Pulumi works
- How Component Resources work
- How configuration is managed
- How infrastructure is deployed
- How state management works
- How the complete project is organized

without referring to any external project documentation.
