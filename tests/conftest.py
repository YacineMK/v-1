import os

for name in ("API_KEY", "GOOGLE_API_KEY", "POSTGRES_USER", "POSTGRES_PASSWORD", "POSTGRES_DB", "SANDBOXD_TOKEN"):
    os.environ[name] = "test"

import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from infra.db.models import Base
from infra.db.postgres import SessionLocal


@pytest.fixture
def session():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    SessionLocal.configure(bind=engine)
    with SessionLocal() as session:
        yield session
