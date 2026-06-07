# AWS Deployment Architecture

Recommended production deployment:

- Amazon EKS for gateway workloads
- Amazon RDS PostgreSQL for service registry and audit logs
- Amazon ElastiCache Redis for rate limiting and caching
- Amazon ECR for container images
- AWS Secrets Manager for JWT/admin secrets
- AWS ALB/NLB for public ingress
- CloudWatch for logs
- Prometheus/Grafana for platform metrics
- IAM roles for service accounts

```mermaid
flowchart TB
  Internet --> ALB[AWS Load Balancer]
  ALB --> EKS[EKS Gateway Pods]
  EKS --> RDS[(RDS PostgreSQL)]
  EKS --> Redis[(ElastiCache Redis)]
  EKS --> Services[Private Microservices]
  EKS --> Prometheus
  Prometheus --> Grafana
  GitHub --> Actions[GitHub Actions]
  Actions --> ECR[ECR]
  ECR --> EKS
```
