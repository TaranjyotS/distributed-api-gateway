# Security Design

- API keys are generated once and stored as SHA-256 hashes.
- JWTs are signed using HS256 by default and validated at the gateway boundary.
- Admin endpoints require a separate admin API key.
- Rate limiting is enforced before downstream routing.
- Secrets are loaded from environment variables and Kubernetes Secrets.
- CI includes linting, tests, Bandit scanning, and Docker build validation.
- Gateway appends `x-request-id` for request traceability.
- Audit logs capture request route, method, client, request ID, and response code.
