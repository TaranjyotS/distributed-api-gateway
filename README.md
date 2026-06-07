<div align="center">

# 🌐 Distributed API Gateway

### Production-ready FastAPI gateway for service discovery, secure routing, API keys, rate limiting, caching, resilience, and observability.

<p>
  <img src="https://img.shields.io/badge/_BACKEND-Python_3.11-3776AB?style=for-the-badge&labelColor=555555&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/_API-FastAPI-009688?style=for-the-badge&labelColor=555555&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/_DATABASE-PostgreSQL-4169E1?style=for-the-badge&labelColor=555555&logo=postgresql&logoColor=white" />
</p>

<p>
  <img src="https://img.shields.io/badge/_CACHE-Redis-DC382D?style=for-the-badge&labelColor=555555&logo=redis&logoColor=white" />
  <img src="https://img.shields.io/badge/_OBSERVABILITY-Prometheus-E6522C?style=for-the-badge&labelColor=555555&logo=prometheus&logoColor=white" />
  <img src="https://img.shields.io/badge/_DASHBOARDS-Grafana-F46800?style=for-the-badge&labelColor=555555&logo=grafana&logoColor=white" />
</p>

<p>
  <img src="https://img.shields.io/badge/_CONTAINERIZED-Docker-2496ED?style=for-the-badge&labelColor=555555&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/_ORCHESTRATION-Kubernetes-326CE5?style=for-the-badge&labelColor=555555&logo=kubernetes&logoColor=white" />
  <img src="https://img.shields.io/badge/_CI/CD-GitHub_Actions-2088FF?style=for-the-badge&labelColor=555555&logo=githubactions&logoColor=white" />
</p>

<p>
  <a href="#-overview">Overview</a> •
  <a href="#-features">Features</a> •
  <a href="#-screenshots">Screenshots</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-api-flow">API Flow</a> •
  <a href="#-observability">Observability</a> •
  <a href="#-troubleshooting">Troubleshooting</a>
</p>

</div>

---

## 📌 Overview

**Distributed API Gateway** is a portfolio-grade platform engineering project that demonstrates how microservice organizations centralize traffic management, authentication, service discovery, request routing, reliability, and observability behind a single controlled entry point.

The project includes a real FastAPI gateway, PostgreSQL-backed service and route registry, Redis-backed rate limiting and caching, API-key and JWT authentication, retry handling, circuit breaker protection, audit logs, Prometheus metrics, Grafana dashboards, Docker Compose, Kubernetes manifests, GitHub Actions, Jenkins, and a bundled mock downstream microservice for end-to-end validation.

This is designed to look and behave like a senior-engineer project suitable for backend, platform, cloud, DevOps, distributed systems, and solutions architecture interviews.

---

## ✨ Features

<table>
<tr>
<td width="33%" valign="top">

### 🧭 Gateway Core

- Dynamic `/gateway/{path}` proxying
- PostgreSQL service registry
- Route registry and matching
- Path prefix mapping
- Mock downstream microservice
- Swagger-documented APIs

</td>
<td width="33%" valign="top">

### 🔐 Security

- Admin API protection
- API key authentication
- Hashed API keys
- JWT bearer token support
- Client onboarding workflow
- Request correlation IDs

</td>
<td width="33%" valign="top">

### ⚙️ Reliability

- Redis rate limiting
- Redis response caching
- Configurable retries
- Circuit breaker pattern
- Timeout handling
- Audit logging

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 📊 Observability

- Prometheus `/metrics`
- Grafana provisioning
- Request counters
- Latency histograms
- Rate limit metrics
- Downstream error metrics

</td>
<td width="33%" valign="top">

### 🚀 DevOps

- Dockerfile
- Docker Compose stack
- Kubernetes manifests
- GitHub Actions CI
- Jenkinsfile
- Environment config

</td>
<td width="33%" valign="top">

### 🧪 Quality

- Unit tests
- Integration-style tests
- Ruff linting
- Bandit scan
- Coverage-ready setup
- Production folder layout

</td>
</tr>
</table>

---

## 🧱 Tech Stack

<div align="center">

<table>
<tr>
<td align="center" width="25%">
<img src="https://skillicons.dev/icons?i=python" width="48"/><br/>
<b>Python</b><br/>
Backend
</td>
<td align="center" width="25%">
<img src="https://skillicons.dev/icons?i=fastapi" width="48"/><br/>
<b>FastAPI</b><br/>
Gateway + Mock Service
</td>
<td align="center" width="25%">
<img src="https://skillicons.dev/icons?i=postgres" width="48"/><br/>
<b>PostgreSQL</b><br/>
Registry + Audit Logs
</td>
<td align="center" width="25%">
<img src="https://skillicons.dev/icons?i=redis" width="48"/><br/>
<b>Redis</b><br/>
Rate Limit + Cache
</td>
</tr>
<tr>
<td align="center">
<img src="https://skillicons.dev/icons?i=docker" width="48"/><br/>
<b>Docker</b><br/>
Containerization
</td>
<td align="center">
<img src="https://skillicons.dev/icons?i=kubernetes" width="48"/><br/>
<b>Kubernetes</b><br/>
Deployment
</td>
<td align="center">
<img src="https://skillicons.dev/icons?i=prometheus" width="48"/><br/>
<b>Prometheus</b><br/>
Metrics
</td>
<td align="center">
<img src="https://skillicons.dev/icons?i=grafana" width="48"/><br/>
<b>Grafana</b><br/>
Dashboards
</td>
</tr>
<tr>
<td align="center">
<img src="https://skillicons.dev/icons?i=githubactions" width="48"/><br/>
<b>GitHub Actions</b><br/>
CI/CD
</td>
<td align="center">
<img src="https://skillicons.dev/icons?i=jenkins" width="48"/><br/>
<b>Jenkins</b><br/>
Pipeline
</td>
<td align="center">
<img src="https://skillicons.dev/icons?i=aws" width="48"/><br/>
<b>AWS</b><br/>
Cloud Architecture
</td>
<td align="center">
<img src="https://img.shields.io/badge/Bandit-Security-111827?style=for-the-badge"/><br/>
<b>Bandit</b><br/>
DevSecOps
</td>
</tr>
</table>

</div>

---

## 📸 Screenshots

### Dashboard

<p align="center">
  <img src="docs/screenshots/dashboard.png" width="45%"/>
</p>

### Swagger Endppints

<p align="center">
  <img src="docs/screenshots/swagger-api-overview.png" width="45%"/>
  <img src="docs/screenshots/readiness-check.png" width="45%"/>
</p>

<p align="center">
  <img src="docs/screenshots/register-service.png" width="45%"/>
  <img src="docs/screenshots/create-route.png" width="45%"/>
</p>

<p align="center">
  <img src="docs/screenshots/create-client.png" width="45%"/>
  <img src="docs/screenshots/create-api-key-redacted.png" width="45%"/>
</p>

### Prometheus

<p align="center">
  <img src="docs/screenshots/prometheus-targets-up.png" width="45%"/>
  <img src="docs/screenshots/prometheus-gateway-requests-total.png" width="45%"/>
  <img src="docs/screenshots/prometheus-request-rate.png" width="45%"/>
</p>

### Grafana

<p align="center">
  <img src="docs/screenshots/grafana-dashboard.png" width="45%"/>
</p>

---

## 🏗️ Architecture

<div align="center">

```mermaid
flowchart TD
    A[Client / API Consumer] --> B[FastAPI Distributed API Gateway]
    B --> C[Request Context Middleware]
    C --> D[Route Lookup]
    D --> E[(PostgreSQL Service + Route Registry)]
    D --> F[Authentication Layer]
    F --> G[API Key / JWT Validation]
    G --> H[Redis Rate Limiter]
    H --> I[Redis Cache]
    I --> J[Retry + Circuit Breaker]
    J --> K[Mock User Microservice]
    B --> L[(PostgreSQL Audit Logs)]
    B --> M[Prometheus Metrics]
    M --> N[Grafana Dashboard]
```

</div>

### 🔄 Gateway Request Flow

```text
Client sends request to /gateway/{path}
        ↓
Gateway normalizes incoming path
        ↓
Route registry resolves matching path_prefix and HTTP method
        ↓
If auth_required=true, gateway validates x-api-key or Authorization: Bearer token
        ↓
Redis enforces client + route rate limit
        ↓
Redis cache is checked for cacheable GET requests
        ↓
Gateway builds upstream URL using service.base_url + upstream_path_prefix + path suffix
        ↓
Request is proxied to the downstream service with timeout + retry handling
        ↓
Circuit breaker records success/failure
        ↓
Response is cached if eligible
        ↓
Audit log is written to PostgreSQL
        ↓
Prometheus metrics are updated
        ↓
Gateway returns downstream response to the client
```

### Example Mapping

|               Gateway Request                 |                      Route Config                         |               Downstream Call              |
|-----------------------------------------------|-----------------------------------------------------------|--------------------------------------------|
| `GET /gateway/health`                         | `path_prefix=""`, `upstream_path_prefix=""`, `method=ANY` | `GET http://mock-user-service:9001/health` |
| `GET /gateway/health` with valid `x-api-key`  | `auth_required=true`                                      | Gateway validates API key before proxying  |
| `GET /gateway/health` repeated multiple times | `cache_enabled=true`, `cache_ttl_seconds=30`              | Response may be served from Redis cache    |

---

## 🗄️ Database Design

<div align="center">

```mermaid
erDiagram
    SERVICES ||--o{ ROUTES : owns
    CLIENTS ||--o{ API_KEYS : owns
    CLIENTS ||--o{ AUDIT_LOGS : generates

    SERVICES {
        string id
        string name
        string base_url
        string health_check_path
        string status
        datetime created_at
    }

    ROUTES {
        string id
        string service_id
        string path_prefix
        string upstream_path_prefix
        string method
        boolean auth_required
        boolean cache_enabled
        integer cache_ttl_seconds
        integer timeout_seconds
        integer retry_count
        integer circuit_failure_threshold
    }

    CLIENTS {
        string id
        string name
        string role
        boolean active
        datetime created_at
    }

    API_KEYS {
        string id
        string client_id
        string key_prefix
        string hashed_key
        boolean active
        datetime created_at
    }

    AUDIT_LOGS {
        string id
        string client_id
        string request_id
        string route
        string method
        integer status_code
        datetime created_at
    }
```

</div>

---

## ⚡ Quick Start

### Prerequisites

| Requirement | Version |
|------------|---------|
| Docker Desktop | Latest stable |
| Python | 3.11+ |
| Git | Any recent version |

### Run the Full Stack

```bash
cp .env.example .env
docker compose down -v --remove-orphans
docker compose up --build
```

Open:

```text
Gateway Console:   http://localhost:8000/dashboard
Swagger API Docs:  http://localhost:8000/docs
Health Check:      http://localhost:8000/health
Mock Service:      http://localhost:8081/health
Prometheus:        http://localhost:9090
Grafana:           http://localhost:3000
```

Grafana login:

```text
admin / admin
```

---

## 🔌 API Flow

### Option A: Bootstrap the Full Demo

```bash
bash sample-data/bootstrap.sh
```

The script creates:

- downstream service registry entry
- authenticated `/users` gateway route
- demo client
- API key
- first successful `/gateway/users` request

Then generate more traffic:

```bash
export API_KEY="PASTE_GENERATED_API_KEY"
bash sample-data/generate-traffic.sh
```

### Option B: Manual Flow

#### 1. Register the mock downstream service

```bash
curl -X POST http://localhost:8000/admin/services \
  -H "x-admin-key: dev-admin-key" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "mock-user-service",
    "base_url": "http://mock-user-service:9001",
    "health_check_path": "/health"
  }'
```

#### 2. Create a gateway route

Use the returned service ID from step 1.

```bash
curl -X POST http://localhost:8000/admin/routes \
  -H "x-admin-key: dev-admin-key" \
  -H "Content-Type: application/json" \
  -d '{
    "service_id": "SERVICE_ID",
    "path_prefix": "/users",
    "upstream_path_prefix": "/users",
    "method": "ANY",
    "auth_required": true,
    "cache_enabled": true,
    "cache_ttl_seconds": 30,
    "timeout_seconds": 3,
    "retry_count": 1,
    "circuit_failure_threshold": 3
  }'
```

#### 3. Create a client

```bash
curl -X POST http://localhost:8000/admin/clients \
  -H "x-admin-key: dev-admin-key" \
  -H "Content-Type: application/json" \
  -d '{"name":"demo-client","role":"consumer"}'
```

#### 4. Generate an API key

```bash
curl -X POST http://localhost:8000/admin/api-keys \
  -H "x-admin-key: dev-admin-key" \
  -H "Content-Type: application/json" \
  -d '{"client_id":"CLIENT_ID"}'
```

Store the returned `api_key`. It is shown only once.

#### 5. Call the gateway

```bash
curl -X GET http://localhost:8000/gateway/users \
  -H "x-api-key: YOUR_GENERATED_API_KEY"
```

Expected response:

```json
{
  "service": "mock-user-service",
  "data": [
    {"id": "usr_001", "name": "Ava Patel", "role": "consumer"},
    {"id": "usr_002", "name": "Noah Singh", "role": "admin"}
  ]
}
```

### Swagger Note

The gateway endpoints expose `x-api-key` and `Authorization` header fields directly in Swagger.

When testing `/gateway/{path}` in Swagger, enter the path without the leading slash:

```text
users
```

Do not enter:

```text
/users
```

Swagger encodes a leading slash as `%2F`, which changes the route path.

---

## 📊 Observability

### Prometheus

Open:

```text
http://localhost:9090/targets
```

The target should be:

```text
http://gateway:8000/metrics  UP
```

Important: `gateway:8000` is a Docker-internal hostname. It works from Prometheus inside Docker, but not from your browser on the host machine. In your browser, use:

```text
http://localhost:8000/metrics
```

Useful Prometheus queries:

```promql
gateway_requests_total
```

```promql
rate(gateway_requests_total[5m])
```

```promql
sum(rate(gateway_requests_total[1m]))
```

```promql
histogram_quantile(0.95, sum(rate(gateway_request_latency_seconds_bucket[5m])) by (le))
```

```promql
gateway_cache_events_total
```

```promql
gateway_rate_limit_blocks_total
```

```promql
gateway_downstream_errors_total
```

### Grafana

Open:

```text
http://localhost:3000
```

Then go to:

```text
Dashboards → API Gateway → Distributed API Gateway Overview
```

Some panels may show `No data` until the related event actually happens:

|       Panel       |     Why It May Be Empty     |             How to Generate Data               |
|-------------------|-----------------------------|------------------------------------------------|
| Gateway Requests  | No traffic yet              | Call `/health`, `/ready`, `/gateway/users`     |
| Latency p95       | Not enough traffic yet      | Run repeated requests                          |
| Rate Limit Blocks | Limit has not been exceeded | Send more requests than the route limit        |
| Downstream Errors | Mock service is healthy     | Stop mock service or route to invalid upstream |

Generate traffic:

```bash
export API_KEY="PASTE_GENERATED_API_KEY"
bash sample-data/generate-traffic.sh
```

---

## 🧪 Testing and Quality Gates

```bash
pip install -r requirements.txt
pytest
coverage run -m pytest && coverage report
ruff check app tests
bandit -r app -x tests
```

Validated quality checks:

```text
pytest: passing
ruff: passing
bandit: passing
```

---

## 🚢 Deployment

### Docker Compose

```bash
docker compose up --build
```

### Kubernetes

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.example.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml
```

### AWS Reference Architecture

```text
Route 53 / CloudFront / ALB
        ↓
AWS EKS or ECS Fargate
        ↓
Distributed API Gateway Pods
        ↓
Amazon RDS PostgreSQL
Amazon ElastiCache Redis
Amazon ECR
CloudWatch Logs
Prometheus + Grafana
AWS Secrets Manager
```

---

## 🛡️ Security Design

<table>
<tr>
<td width="50%" valign="top">

### Included

- Admin API protection
- API key authentication
- API key hashing
- JWT bearer support
- Environment-based secrets
- Pydantic validation
- Bandit security scan
- Request correlation IDs
- No committed real secrets

</td>
<td width="50%" valign="top">

### Production Enhancements

- AWS Secrets Manager
- TLS termination at ALB/API Gateway
- WAF rules
- OAuth2/OIDC integration
- Redis-backed distributed circuit breaker
- OpenTelemetry traces
- Centralized SIEM logging
- mTLS for internal services

</td>
</tr>
</table>

---

## 🧠 What This Project Demonstrates

|      Skill Area      |                  Demonstrated Through                    |
|----------------------|----------------------------------------------------------|
| Backend Engineering  | FastAPI routing, middleware, proxying, validation        |
| Distributed Systems  | Gateway routing, retries, circuit breaker, rate limiting |
| Platform Engineering | Service registry, route registry, client onboarding      |
| Security Engineering | API keys, JWT, admin controls, hashed secrets            |
| Data Engineering     | PostgreSQL schema, audit logs, operational data model    |
| DevOps               | Docker, Kubernetes, GitHub Actions, Jenkins              |
| Observability        | Prometheus metrics, Grafana dashboard, request IDs       |
| Cloud Architecture   | AWS-ready deployment design with RDS and ElastiCache     |
| Testing              | Unit and integration-style gateway tests                 |

---

<details>
<summary><strong>📁 Folder Structure</strong></summary>

```text
distributed-api-gateway/
├── app/
│   ├── api/                    # health, auth, admin, gateway routes
│   ├── core/                   # config, security, metrics, logging
│   ├── db/                     # SQLAlchemy session/bootstrap
│   ├── middleware/             # request context + metrics middleware
│   ├── models/                 # database entities
│   ├── schemas/                # Pydantic DTOs
│   ├── services/               # router, Redis, rate limiter, circuit breaker
│   └── main.py                 # FastAPI app + dashboard
├── mock_services/              # downstream user microservice for demo traffic
├── docs/
│   ├── screenshots/            # README screenshots
│   ├── api-spec.md
│   ├── aws-architecture.md
│   └── security.md
├── k8s/                        # Kubernetes manifests
├── monitoring/                 # Prometheus + Grafana provisioning
├── sample-data/                # bootstrap and traffic scripts
├── tests/                      # unit and integration-style tests
├── .github/workflows/ci.yml    # GitHub Actions pipeline
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── Makefile
├── requirements.txt
└── README.md
```

</details>

---

## 🧰 Troubleshooting

<details>
<summary><strong>Gateway returns Example Domain or 404 from Cloudflare</strong></summary>

That means the gateway is working but the registered service points to `https://example.com` or another placeholder upstream.

Register the included Docker Compose mock service instead:

```json
{
  "name": "mock-user-service",
  "base_url": "http://mock-user-service:9001",
  "health_check_path": "/health"
}
```

Then create a route with:

```json
{
  "path_prefix": "/users",
  "upstream_path_prefix": "/users",
  "method": "ANY"
}
```

</details>

<details>
<summary><strong>Swagger gateway route says “Valid API key or JWT required”</strong></summary>

The route requires authentication.

Use the `x-api-key` field shown in the Swagger gateway endpoint after clicking **Try it out**.

Also enter the path without a leading slash:

```text
users
```

Not:

```text
/users
```

</details>

<details>
<summary><strong>I clicked Prometheus target `gateway:8000` and browser cannot open it</strong></summary>

That is expected.

`gateway` is a Docker Compose service name and only resolves inside the Docker network.

Use this in your browser instead:

```text
http://localhost:8000/metrics
```

</details>

<details>
<summary><strong>Grafana shows No data</strong></summary>

Generate traffic first:

```bash
export API_KEY="PASTE_GENERATED_API_KEY"
bash sample-data/generate-traffic.sh
```

Rate-limit and downstream-error panels remain empty until those events occur.

</details>

<details>
<summary><strong>Docker Compose starts Prometheus/Grafana but not Swagger</strong></summary>

Check gateway logs:

```bash
docker compose logs gateway
```

Then restart cleanly:

```bash
docker compose down -v --remove-orphans
docker compose up --build
```

</details>

<details>
<summary><strong>PostgreSQL or Redis connection errors on startup</strong></summary>

The app includes startup retries, but a clean volume reset usually fixes stale local state:

```bash
docker compose down -v --remove-orphans
docker compose up --build
```

</details>

---

## 🗺️ Roadmap

| Priority |                      Improvement                        |
|----------|---------------------------------------------------------|
|   High   | Add OpenTelemetry distributed tracing                   |
|   High   | Add Redis-backed distributed circuit breaker state      |
|   High   | Add OAuth2/OIDC identity provider integration           |
|  Medium  | Add admin dashboard CRUD controls for services/routes   |
|  Medium  | Add per-client quota policies                           |
|  Medium  | Add route-level transformation plugins                  |
|  Medium  | Add service health polling and automatic status updates |
|   Low    | Add Terraform AWS deployment module                     |
|   Low    | Add canary deployment strategy                          |

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## ⚠️ Disclaimer

This project is built for portfolio, learning, and authorized internal platform engineering use cases.

Do not expose development credentials, local API keys, or test secrets in public environments.
