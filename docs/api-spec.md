# API Specification

## Admin Authentication

All `/admin/*` endpoints and `/auth/token` require:

```http
x-admin-key: dev-admin-key
```

## Gateway Authentication

Gateway routes support either API key auth or JWT bearer auth:

```http
x-api-key: dag_xxx
```

```http
Authorization: Bearer <jwt>
```

The Swagger gateway endpoints expose both header fields directly.

When testing `/gateway/{path}` in Swagger, enter the path without a leading slash.

Use:

```text
users
```

Do not use:

```text
/users
```

## Admin Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/admin/services` | Register a downstream service |
| GET | `/admin/services` | List services |
| POST | `/admin/routes` | Create a route mapping |
| GET | `/admin/routes` | List routes |
| POST | `/admin/clients` | Create API consumer |
| POST | `/admin/api-keys` | Generate API key |
| POST | `/auth/token` | Generate JWT token |

## Gateway Endpoint

```http
ANY /gateway/{path:path}
```

## Observability Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Basic health check |
| GET | `/ready` | Readiness check |
| GET | `/metrics` | Prometheus metrics |
| GET | `/dashboard` | Lightweight browser console |
