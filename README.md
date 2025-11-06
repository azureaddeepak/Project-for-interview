# AKS Microservice Project

This project provisions a production-like environment on Azure Kubernetes Service (AKS) to host a small microservice-based application, implements monitoring, enforces Terraform security scanning, and automates deployments.

## Project Structure

```
aks-microservice-project/
├── terraform/          # Infrastructure as Code
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
├── app/                # Sample microservice application
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── k8s/                # Kubernetes manifests
│   ├── deployment.yml
│   └── service.yml
├── helm/               # Helm charts for monitoring
│   ├── prometheus/
│   └── grafana/
├── .github/workflows/  # CI/CD pipeline
├── docs/               # Documentation
└── .checkov.yml        # Security scanning configuration
```

## Prerequisites

- Azure CLI installed and configured
- Terraform >= 1.5.0
- kubectl
- Helm
- Docker
- GitHub repository with Actions enabled

## Setup Instructions

### 1. Infrastructure Provisioning

Navigate to the terraform directory and initialize:

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

### 2. Configure GitHub Secrets

Set up the following secrets in your GitHub repository:

- `AZURE_CREDENTIALS`: Azure service principal credentials
- `ACR_USERNAME`: Azure Container Registry username
- `ACR_PASSWORD`: Azure Container Registry password

### 3. Deploy Monitoring Stack

After AKS is provisioned, deploy Prometheus and Grafana:

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm install prometheus prometheus-community/prometheus -f helm/prometheus/values.yaml
kubectl apply -f helm/prometheus/service-monitor.yml
kubectl apply -f helm/grafana/dashboard.yml
```

### 4. CI/CD Pipeline

The GitHub Actions workflow will automatically:

1. Validate Terraform configuration
2. Run security scans with Checkov
3. Build and push Docker images
4. Deploy to AKS

## Access Information

### Application
- URL: Obtain from AKS LoadBalancer service
- Health check: `GET /health`
- Metrics: `GET /metrics`

### Grafana
- URL: Obtain from Grafana LoadBalancer service
- Username: admin
- Password: admin
- Dashboard: Microservice Application Dashboard

### Prometheus
- URL: Obtain from Prometheus LoadBalancer service

## Security Scanning

Terraform code is scanned using Checkov. The scan results are available in the GitHub Actions logs and can be exported to JSON format.

## Monitoring

The application exposes Prometheus metrics for:
- Request count
- Request latency
- CPU and memory usage

Daily performance reports can be generated from Grafana dashboards.

## Assumptions

- Azure subscription with sufficient permissions
- Default resource group and cluster names can be customized
- Basic networking configuration (can be enhanced for production)
- Sample application is for demonstration purposes

## Design Decisions

- Used Azure CNI for networking
- System-assigned managed identity for AKS
- Basic RBAC setup (can be extended)
- Helm for monitoring stack deployment
- GitHub Actions for CI/CD automation
- Prometheus client library for application metrics