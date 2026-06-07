import hashlib
import httpx
from fastapi import HTTPException, Request, Response, status
from sqlalchemy.orm import Session
from app.models.entities import Route, AuditLog
from app.services.redis_client import cache_get, cache_set
from app.services.circuit_breaker import circuit_breaker
from app.core.metrics import CACHE_EVENTS, DOWNSTREAM_ERRORS

HOP_BY_HOP_HEADERS = {"host", "connection", "keep-alive", "proxy-authenticate", "proxy-authorization", "te", "trailers", "transfer-encoding", "upgrade"}


def find_route(db: Session, path: str, method: str) -> Route | None:
    routes = db.query(Route).all()
    matches = [r for r in routes if path.startswith(r.path_prefix) and (r.method.upper() in {"ANY", method.upper()})]
    return max(matches, key=lambda r: len(r.path_prefix), default=None)


def build_upstream_url(route: Route, incoming_path: str, query_string: str) -> str:
    suffix = incoming_path[len(route.path_prefix):]
    upstream_path = f"{route.upstream_path_prefix}{suffix}" or "/"
    url = f"{route.service.base_url.rstrip('/')}/{upstream_path.lstrip('/')}"
    return f"{url}?{query_string}" if query_string else url


def cache_key(request: Request, route: Route) -> str:
    raw = f"{request.method}:{route.id}:{request.url.path}:{request.url.query}"
    return "cache:" + hashlib.sha256(raw.encode()).hexdigest()


async def proxy_request(db: Session, request: Request, route: Route, client_id: str | None) -> Response:
    request_id = getattr(request.state, "request_id", "unknown")
    if not circuit_breaker.allow(route.service.name):
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Circuit breaker open")

    if route.cache_enabled and request.method.upper() == "GET":
        cached = cache_get(cache_key(request, route))
        if cached:
            CACHE_EVENTS.labels(event="hit").inc()
            return Response(content=cached["body"], status_code=cached["status_code"], media_type=cached.get("content_type"))
        CACHE_EVENTS.labels(event="miss").inc()

    headers = {k: v for k, v in request.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS}
    headers["x-request-id"] = request_id
    body = await request.body()
    upstream_url = build_upstream_url(route, request.url.path.replace('/gateway','',1), request.url.query)

    last_exc: Exception | None = None
    for _ in range(route.retry_count + 1):
        try:
            async with httpx.AsyncClient(timeout=route.timeout_seconds, follow_redirects=False) as client:
                upstream_response = await client.request(request.method, upstream_url, headers=headers, content=body)
            circuit_breaker.record_success(route.service.name)
            response_headers = {k: v for k, v in upstream_response.headers.items() if k.lower() not in HOP_BY_HOP_HEADERS}
            response = Response(content=upstream_response.content, status_code=upstream_response.status_code, headers=response_headers, media_type=upstream_response.headers.get("content-type"))
            if route.cache_enabled and request.method.upper() == "GET" and upstream_response.status_code == 200:
                cache_set(cache_key(request, route), {"body": upstream_response.text, "status_code": 200, "content_type": upstream_response.headers.get("content-type")}, route.cache_ttl_seconds)
                CACHE_EVENTS.labels(event="write").inc()
            db.add(AuditLog(client_id=client_id, request_id=request_id, route=request.url.path, method=request.method, status_code=upstream_response.status_code))
            db.commit()
            return response
        except Exception as exc:  # network boundary
            last_exc = exc
            circuit_breaker.record_failure(route.service.name, route.circuit_failure_threshold)
            DOWNSTREAM_ERRORS.labels(service=route.service.name).inc()
    raise HTTPException(status_code=502, detail=f"Downstream service unavailable: {last_exc}")
