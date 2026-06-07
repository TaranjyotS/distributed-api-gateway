from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response

REQUEST_COUNT = Counter("gateway_requests_total", "Total gateway requests", ["method", "route", "status"])
REQUEST_LATENCY = Histogram("gateway_request_latency_seconds", "Gateway request latency", ["route"])
CACHE_EVENTS = Counter("gateway_cache_events_total", "Cache events", ["event"])
RATE_LIMIT_BLOCKS = Counter("gateway_rate_limit_blocks_total", "Rate-limit blocks", ["route"])
CIRCUIT_OPEN = Gauge("gateway_circuit_open", "Circuit breaker state", ["service"])
DOWNSTREAM_ERRORS = Counter("gateway_downstream_errors_total", "Downstream errors", ["service"])


def metrics_response() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
