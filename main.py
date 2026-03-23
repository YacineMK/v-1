from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = os.getenv("GEMINI_KEY", "")

from fastapi import FastAPI
from loguru import logger
from tortoise.contrib.fastapi import register_tortoise

from infra.db.postgres import TORTOISE_CONFIG
from infra.cache.redis import connect_redis
from api.router import router
import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Connecting to Redis...")
    connect_redis()
    logger.info("Redis connected")
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router)

# Register Tortoise ORM with FastAPI — this sets up the TortoiseContext
# properly so it's available in all request handlers
register_tortoise(
    app,
    config=TORTOISE_CONFIG,
    generate_schemas=True,
    add_exception_handlers=True,
)

logger.info("FastAPI application initialized")

if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=7777, reload=True)
