from pydantic import BaseModel, Field, HttpUrl


class ServiceCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    base_url: HttpUrl
    health_check_path: str = "/health"


class ServiceOut(BaseModel):
    id: str
    name: str
    base_url: str
    health_check_path: str
    status: str
    model_config = {"from_attributes": True}


class RouteCreate(BaseModel):
    service_id: str
    path_prefix: str = Field(pattern=r"^/")
    upstream_path_prefix: str = ""
    method: str = "ANY"
    auth_required: bool = True
    cache_enabled: bool = False
    cache_ttl_seconds: int = 30
    timeout_seconds: int = 3
    retry_count: int = 1
    circuit_failure_threshold: int = 3


class RouteOut(RouteCreate):
    id: str
    model_config = {"from_attributes": True}


class ClientCreate(BaseModel):
    name: str
    role: str = "consumer"


class ClientOut(BaseModel):
    id: str
    name: str
    role: str
    active: bool
    model_config = {"from_attributes": True}


class ApiKeyCreate(BaseModel):
    client_id: str


class ApiKeyCreated(BaseModel):
    key_id: str
    client_id: str
    api_key: str
    warning: str = "Store this value securely. It is shown only once."


class TokenRequest(BaseModel):
    subject: str
    role: str = "consumer"


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
