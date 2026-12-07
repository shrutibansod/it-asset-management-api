
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base
from app.dependencies import get_db
from app.core.config import settings

# Not used directly: importing the models registers their tables on
# Base.metadata, which create_all and drop_all below depend on
from app.models import Employee, Asset, AssetAssignment  # noqa: F401

# Use a separate database for testing
TEST_DATABASE_URL = (
    settings.DATABASE_URL.rsplit("/", 1)[0]
    + "/asset_management_test"
)

test_engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture
def client():

    # Reset test database before each test
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    # Replace the normal database dependency with test database
    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()

    Base.metadata.drop_all(bind=test_engine)
