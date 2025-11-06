# Terraform Setup and Deployment

## Overview

This document provides detailed instructions for setting up and deploying the Azure infrastructure using Terraform.

## Prerequisites

- Azure CLI installed and authenticated
- Terraform >= 1.5.0 installed
- Azure subscription with appropriate permissions

## Configuration Files

### main.tf
Contains the main infrastructure resources:
- Resource group
- AKS cluster with security best practices
- Azure Container Registry
- Role assignments for ACR pull access

### variables.tf
Defines input variables for customization:
- Resource group name and location
- Cluster configuration
- Node pool settings

### outputs.tf
Exposes important information after deployment:
- Resource group name
- Cluster name
- Kubeconfig details
- ACR login server

## Security Best Practices Implemented

1. **Identity Management**: System-assigned managed identity for AKS
2. **Network Security**: Azure CNI networking with standard load balancer
3. **Access Control**: ACR pull role assignment for AKS kubelet identity
4. **Secrets Management**: No hardcoded secrets in Terraform code

## Deployment Steps

1. **Initialize Terraform**:
   ```bash
   terraform init
   ```

2. **Review the plan**:
   ```bash
   terraform plan
   ```

3. **Apply the configuration**:
   ```bash
   terraform apply
   ```

4. **Configure kubectl**:
   ```bash
   az aks get-credentials --resource-group aks-microservice-rg --name aks-microservice-cluster
   ```

## Security Scanning

The Terraform code is scanned using Checkov before deployment. The scan checks for:
- Azure-specific security best practices
- General infrastructure security issues
- Compliance with CIS benchmarks

## Cleanup

To destroy the infrastructure:
```bash
terraform destroy
```

## Customization

Modify variables in `variables.tf` or override them during apply:
```bash
terraform apply -var="node_count=3" -var="vm_size=Standard_DS3_v2"