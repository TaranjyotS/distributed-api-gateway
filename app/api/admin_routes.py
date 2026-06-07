from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.security import generate_api_key, hash_api_key, require_admin
from app.db.session import get_db
from app.models.entities import ApiKey, Client, Route, Service
from app.schemas.dto import (
    ApiKeyCreate,
    ApiKeyCreated,
    ClientCreate,
    ClientOut,
    RouteCreate,
    RouteOut,
    ServiceCreate,
    ServiceOut,
)

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.post("/services", response_model=ServiceOut, status_code=201)
def create_service(payload: ServiceCreate, db: Session = Depends(get_db)):
    service = Service(
        name=payload.name,
        base_url=str(payload.base_url).rstrip("/"),
        health_check_path=payload.health_check_path,
    )
    db.add(service)
    db.commit()
    db.refresh(service)
    return service


@router.get("/services", response_model=list[ServiceOut])
def list_services(db: Session = Depends(get_db)):
    return db.query(Service).all()


@router.post("/routes", response_model=RouteOut, status_code=201)
def create_route(payload: RouteCreate, db: Session = Depends(get_db)):
    if not db.get(Service, payload.service_id):
        raise HTTPException(404, "Service not found")
    route = Route(**payload.model_dump())
    db.add(route)
    db.commit()
    db.refresh(route)
    return route


@router.get("/routes", response_model=list[RouteOut])
def list_routes(db: Session = Depends(get_db)):
    return db.query(Route).all()


@router.post("/clients", response_model=ClientOut, status_code=201)
def create_client(payload: ClientCreate, db: Session = Depends(get_db)):
    client = Client(**payload.model_dump())
    db.add(client)
    db.commit()
    db.refresh(client)
    return client


@router.post("/api-keys", response_model=ApiKeyCreated, status_code=201)
def create_api_key(payload: ApiKeyCreate, db: Session = Depends(get_db)):
    client = db.get(Client, payload.client_id)
    if not client:
        raise HTTPException(404, "Client not found")
    raw_key = generate_api_key()
    record = ApiKey(
        client_id=client.id,
        key_prefix=raw_key[:12],
        hashed_key=hash_api_key(raw_key),
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return ApiKeyCreated(key_id=record.id, client_id=client.id, api_key=raw_key)
