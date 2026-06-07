from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Mock User Service",
    description="Small downstream microservice used to validate gateway routing, authentication, caching, rate limiting, and observability.",
    version="1.0.0",
)


class UserCreate(BaseModel):
    name: str
    email: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"service": "mock-user-service", "status": "healthy"}


@app.get("/users")
def list_users() -> dict[str, object]:
    return {
        "service": "mock-user-service",
        "data": [
            {"id": "usr_001", "name": "Ava Patel", "role": "consumer"},
            {"id": "usr_002", "name": "Noah Singh", "role": "admin"},
        ],
    }


@app.get("/users/profile")
def profile() -> dict[str, object]:
    return {
        "service": "mock-user-service",
        "profile": {
            "id": "usr_001",
            "name": "Demo Consumer",
            "plan": "enterprise",
            "region": "ca-central-1",
        },
    }


@app.post("/users")
def create_user(payload: UserCreate) -> dict[str, object]:
    return {
        "service": "mock-user-service",
        "created": True,
        "user": {"id": "usr_new", "name": payload.name, "email": payload.email},
    }


@app.get("/orders")
def list_orders() -> dict[str, object]:
    return {
        "service": "mock-user-service",
        "orders": [
            {"id": "ord_1001", "amount": 129.99, "status": "paid"},
            {"id": "ord_1002", "amount": 49.50, "status": "pending"},
        ],
    }
