# CI/CD Pipeline Workflow

## Overview

This document describes the GitHub Actions CI/CD pipeline that automates the build, security scanning, and deployment process.

## Pipeline Stages

### 1. Terraform Validation
- **Purpose**: Ensure Terraform code is syntactically correct and follows best practices
- **Steps**:
  - Checkout code
  - Setup Terraform
  - Format check (`terraform fmt -check`)
  - Initialize (`terraform init`)
  - Validate (`terraform validate`)

### 2. Security Scanning
- **Purpose**: Scan Terraform code for security vulnerabilities and compliance issues
- **Tool**: Checkov
- **Steps**:
  - Run Checkov against terraform directory
  - Generate CLI and JSON reports
  - Fail pipeline if critical issues found

### 3. Build and Push
- **Purpose**: Build Docker image and push to Azure Container Registry
- **Prerequisites**: Successful validation and security scan
- **Steps**:
  - Login to Azure Container Registry
  - Build Docker image with commit SHA as tag
  - Push image to ACR

### 4. Deploy to AKS
- **Purpose**: Deploy application to Kubernetes cluster
- **Prerequisites**: Successful build
- **Steps**:
  - Azure login with service principal
  - Set kubectl context to AKS cluster
  - Apply Kubernetes manifests
  - Wait for rollout completion

## Required Secrets

Configure the following in GitHub repository settings:

- `AZURE_CREDENTIALS`: JSON object with Azure service principal credentials
- `ACR_USERNAME`: ACR admin username
- `ACR_PASSWORD`: ACR admin password

## Triggers

- Push to `main` branch
- Pull requests to `main` branch

## Security Scan Results

Checkov results are displayed in the Actions logs and can be downloaded as JSON. The scan covers:
- Azure resource configurations
- Network security
- Identity and access management
- Encryption settings
- Compliance with CIS benchmarks

## Manual Deployment

For manual deployments or rollbacks:

```bash
# Update image tag in k8s/deployment.yml
kubectl apply -f k8s/
kubectl rollout status deployment/microservice-app
```

## Monitoring Deployments

Monitor deployment status:
```bash
kubectl get deployments
kubectl get pods
kubectl logs -f deployment/microservice-app