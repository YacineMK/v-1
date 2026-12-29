from contextlib import asynccontextmanager

from fastapi import FastAPI

from infra.db.models import Base
from infra.db.postgres import engine
from server.endpoints import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Website Builder", lifespan=lifespan)
app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}
