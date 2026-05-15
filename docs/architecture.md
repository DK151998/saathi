# Saathi — Architecture

## Overview
Saathi is a microservices-based AI companion chatbot deployed on Azure Kubernetes Service (AKS). Users sign up, log in, and chat with an LLM-powered persona that responds as a flirty, attentive companion.

## Services

| Service | Responsibility | Tech |
|---|---|---|
| `auth` | Signup, login, JWT issuance | FastAPI, PostgreSQL |
| `chat-gateway` | WebSocket handling, message routing | FastAPI, Redis |
| `persona` | LLM prompt construction & response generation | FastAPI, Groq API |
| `history` | Persist conversation history per user | FastAPI, PostgreSQL |
| `notification` | Async email/SMS dispatch | FastAPI, RabbitMQ consumer |
| `analytics` | Aggregate engagement metrics | FastAPI, Kafka consumer |

## Data Stores
- **PostgreSQL** — user accounts, message history
- **Redis** — sessions, recent-message cache, rate limiting

## Messaging
- **Kafka** — event stream (`message.sent`, `user.signed_up`, etc.) for analytics
- **RabbitMQ** — task queue for notification dispatch (more reliable than Kafka for one-shot async jobs)

## Secrets
- **HashiCorp Vault** — DB passwords, LLM API keys, JWT signing secrets

## Observability
- **Prometheus** — metrics scraping from each service
- **Grafana** — dashboards & alerting
- **Loki + Promtail** — centralized logs

## Deployment
- **AKS** — Kubernetes cluster on Azure (Free tier, 1 node initially)
- **Terraform** — all infra provisioned as code
- **Ansible** — node config (when applicable)
- **Helm** — service deployment + 3rd-party charts (Kafka, RabbitMQ, etc.)

## CI/CD
- **GitHub Actions** — build, test, push images to ACR on every commit to `main`
- **Azure DevOps Pipelines** — deploy to AKS (dev → staging → prod namespaces)

## Diagram
TBD — will be added in Day 7 once services are scaffolded.
