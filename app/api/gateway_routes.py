from types import SimpleNamespace

from fastapi import APIRouter, Depends, Header, HTTPException, Request
from sqlalchemy.orm import Session

from app.core.metrics import RATE_LIMIT_BLOCKS
from app.core.security import authenticate_api_key, verify_jwt
from app.db.session import get_db
from app.services.rate_limiter import rate_limiter
from app.services.router import find_route, proxy_request

router = APIRouter(tags=["gateway"])


@router.api_route(
    "/gateway/{path:path}",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
)
async def gateway(
    path: str,
    request: Request,
    db: Session = Depends(get_db),
    x_api_key: str | None = Header(default=None, alias="x-api-key", description="Client API key generated from /admin/api-keys"),
    authorization: str | None = Header(default=None, description="Optional Bearer JWT generated from /auth/token"),
):
    normalized_path = "/" + path
    route = find_route(db, normalized_path, request.method)
    if not route:
        raise HTTPException(404, "No matching route registered")

    client = None
    if route.auth_required:
        api_key = x_api_key
        bearer = authorization or ""
        if api_key:
            client = authenticate_api_key(db, api_key)
        elif bearer.lower().startswith("bearer "):
            claims = verify_jwt(bearer.split(" ", 1)[1])
            client = SimpleNamespace(id=claims.get("sub"), role=claims.get("role"))
        if not client:
            raise HTTPException(401, "Valid API key or JWT required")

    client_id = getattr(client, "id", "anonymous") if client else "anonymous"
    if not rate_limiter.allow(client_id, route.path_prefix):
        RATE_LIMIT_BLOCKS.labels(route=route.path_prefix).inc()
        raise HTTPException(429, "Rate limit exceeded")

    return await proxy_request(db, request, route, client_id)
