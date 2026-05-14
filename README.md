# Saathi — AI Companion Chatbot

End-to-end DevOps learning project. Deploys a microservices chatbot to Azure Kubernetes Service using Terraform, Ansible, Helm, Kafka, RabbitMQ, Vault, Prometheus, and Grafana.

## Status
🚧 Day 1 of 30 — project scaffolding

## Architecture
TBD — diagram coming in Day 7.

## Stack
- **App:** Python (FastAPI), minimal HTML/JS frontend
- **Data:** PostgreSQL, Redis
- **Messaging:** Kafka, RabbitMQ
- **Secrets:** HashiCorp Vault
- **Orchestration:** Kubernetes (AKS), Helm
- **IaC:** Terraform, Ansible
- **CI/CD:** GitHub Actions, Azure DevOps
- **Observability:** Prometheus, Grafana, Loki

## Repo layout
- `services/` — microservices (one folder each)
- `frontend/` — chat UI
- `infra/terraform/` — Azure infra as code
- `infra/ansible/` — config management
- `infra/kubernetes/` — raw K8s manifests
- `infra/helm/` — Helm charts
- `.github/workflows/` — CI pipelines
- `docs/` — architecture docs, runbooks
