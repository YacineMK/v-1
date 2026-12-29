from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker

from utils.settings import config

engine = create_engine(
    URL.create(
        "postgresql",
        username=config.POSTGRES_USER,
        password=config.POSTGRES_PASSWORD,
        host=config.POSTGRES_HOST,
        port=config.POSTGRES_PORT,
        database=config.POSTGRES_DB,
    ),
    pool_pre_ping=True,
)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


def get_db():
    with SessionLocal() as session:
        yield session
