from contextlib import asynccontextmanager
from src.db.main import init_db
from fastapi import FastAPI
from src.Routes.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(router)
