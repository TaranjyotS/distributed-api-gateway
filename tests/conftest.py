import os
os.environ["DATABASE_URL"] = "sqlite:///./test_gateway.db"
os.environ["ADMIN_API_KEY"] = "test-admin"

import pytest
from fastapi.testclient import TestClient
from app.db.session import Base, engine
from app.main import app

@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)
