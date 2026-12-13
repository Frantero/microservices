from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn

from app.router import router
from app.database import engine
from app.models import Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router)

if "__main__" == __name__:
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


