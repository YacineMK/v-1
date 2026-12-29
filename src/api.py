from contextlib import asynccontextmanager
from fastapi import FastAPI
from loguru import logger
from infra.db.models import Base
from infra.db.postgres import engine
from infra.cache.redis import redis_bus
from server.endpoints import router
import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_bus.connect()
    redis_bus.client.ping()
    Base.metadata.create_all(engine)
    logger.info("Redis connected")
    logger.info("PostgreSQL connected")
    yield
    logger.info("Shutdown")


app = FastAPI(lifespan=lifespan)
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run("api:app", host="127.0.0.1", port=7777, reload=False)