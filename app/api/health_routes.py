from fastapi import APIRouter
from app.core.metrics import metrics_response

router = APIRouter(tags=["health"])

@router.get("/health")
def health():
    return {"status": "ok", "service": "distributed-api-gateway"}

@router.get("/ready")
def ready():
    return {"status": "ready"}

@router.get("/metrics")
def metrics():
    return metrics_response()
