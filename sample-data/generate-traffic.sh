#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"
API_KEY="${API_KEY:?Set API_KEY to a generated client API key first}"
REQUESTS="${REQUESTS:-40}"

for i in $(seq 1 "$REQUESTS"); do
  curl -fsS "$BASE_URL/gateway/users" -H "x-api-key: $API_KEY" >/dev/null || true
  echo "request $i sent"
  sleep 0.2
done

echo "Traffic generated. Open Prometheus/Grafana and refresh dashboards."
