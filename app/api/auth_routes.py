from fastapi import APIRouter, Depends
from app.core.security import create_access_token, require_admin
from app.schemas.dto import TokenRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/token", response_model=TokenResponse, dependencies=[Depends(require_admin)])
def issue_token(payload: TokenRequest):
    return TokenResponse(access_token=create_access_token(payload.subject, payload.role))
