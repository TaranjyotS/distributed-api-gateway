#!/usr/bin/env bash
set -euo pipefail

ADMIN_KEY="${ADMIN_KEY:-dev-admin-key}"
BASE_URL="${BASE_URL:-http://localhost:8000}"

echo "Checking gateway health..."
curl -fsS "$BASE_URL/health" | jq .

echo "Creating mock service..."
SERVICE_RESPONSE=$(curl -fsS -X POST "$BASE_URL/admin/services" \
  -H "x-admin-key: $ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"mock-user-service","base_url":"http://mock-user-service:8080","health_check_path":"/health"}' || true)

echo "$SERVICE_RESPONSE"
SERVICE_ID=$(curl -fsS "$BASE_URL/admin/services" -H "x-admin-key: $ADMIN_KEY" | jq -r '.[] | select(.name=="mock-user-service") | .id' | head -n 1)

if [ -z "$SERVICE_ID" ]; then
  echo "Could not resolve service id"
  exit 1
fi

echo "Creating /users route..."
curl -fsS -X POST "$BASE_URL/admin/routes" \
  -H "x-admin-key: $ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"service_id\":\"$SERVICE_ID\",\"path_prefix\":\"/users\",\"method\":\"ANY\",\"auth_required\":false,\"cache_enabled\":true}" || true

echo "Calling gateway proxy..."
curl -fsS "$BASE_URL/gateway/users"

echo
echo "Checking Prometheus metrics..."
curl -fsS "$BASE_URL/metrics" | grep -E "gateway_requests_total|gateway_request_latency_seconds" | head
