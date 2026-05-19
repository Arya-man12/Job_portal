import pytest
import fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.database import Base,get_db
from main import app

SQLALCHEMY_DATABASE_URL="sqllite:///./test.db"
engine=create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal=sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)
def override_db():
    db=TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
app.dependency.overrides[get_db]=override_db
@pytest.fixture
def client():
    return TestClient(app)
