from fastapi.testclient import TestClient
from app.main import app
from app.database import Base
from tests.database import engine , TestingSessionLocal
from app.database import get_db
from app.main import app
import pytest





def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db

    finally:
        db.close()
        
app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield