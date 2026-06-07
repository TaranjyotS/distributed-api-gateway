#!/usr/bin/env bash
set -euo pipefail

ADMIN_KEY="${ADMIN_KEY:-dev-admin-key}"
BASE_URL="${BASE_URL:-http://localhost:8000}"

echo "Creating downstream service registry entry..."
SERVICE_ID=$(curl -fsS -X POST "$BASE_URL/admin/services" \
  -H "x-admin-key: $ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"mock-user-service","base_url":"http://mock-user-service:9001","health_check_path":"/health"}' \
  | python -c "import sys,json; print(json.load(sys.stdin)['id'])")

echo "Creating authenticated /users gateway route..."
curl -fsS -X POST "$BASE_URL/admin/routes" \
  -H "x-admin-key: $ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"service_id\":\"$SERVICE_ID\",\"path_prefix\":\"/users\",\"upstream_path_prefix\":\"/users\",\"method\":\"ANY\",\"auth_required\":true,\"cache_enabled\":true,\"cache_ttl_seconds\":30,\"timeout_seconds\":3,\"retry_count\":1,\"circuit_failure_threshold\":3}" \
  | python -m json.tool

echo "Creating client..."
CLIENT_ID=$(curl -fsS -X POST "$BASE_URL/admin/clients" \
  -H "x-admin-key: $ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"demo-client","role":"consumer"}' \
  | python -c "import sys,json; print(json.load(sys.stdin)['id'])")

echo "Generating API key..."
API_KEY=$(curl -fsS -X POST "$BASE_URL/admin/api-keys" \
  -H "x-admin-key: $ADMIN_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"client_id\":\"$CLIENT_ID\"}" \
  | python -c "import sys,json; print(json.load(sys.stdin)['api_key'])")

echo "\nAPI key generated. Save this value for local testing:"
echo "$API_KEY"

echo "\nTesting gateway route..."
curl -fsS "$BASE_URL/gateway/users" -H "x-api-key: $API_KEY" | python -m json.tool
