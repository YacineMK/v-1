from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from utils.settings import config
from infra.db.models import Base
from typing import Optional


class PostgresDB:
    _instance: Optional["PostgresDB"] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "_initialized") and self._initialized:
            return
        
        url = f"postgresql://{config.POSTGRES_USER}:{config.POSTGRES_PASSWORD}@{config.POSTGRES_HOST}:{config.POSTGRES_PORT}/{config.POSTGRES_DB}"
        self.engine = create_engine(url, echo=False)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        Base.metadata.create_all(bind=self.engine)
        self._initialized = True
        print(f"[DB] Connected to PostgreSQL")

    def get_session(self):
        return self.SessionLocal()


db = PostgresDB()


def get_db():
    session = db.get_session()
    try:
        yield session
    finally:
        session.close()
