import time
import uuid
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from app.core.metrics import REQUEST_COUNT, REQUEST_LATENCY

class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request.state.request_id = request.headers.get("x-request-id", str(uuid.uuid4()))
        start = time.perf_counter()
        response = await call_next(request)
        route = request.url.path
        elapsed = time.perf_counter() - start
        REQUEST_LATENCY.labels(route=route).observe(elapsed)
        REQUEST_COUNT.labels(method=request.method, route=route, status=str(response.status_code)).inc()
        response.headers["x-request-id"] = request.state.request_id
        return response
