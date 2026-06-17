from fastapi import FastAPI
from contextlib import asynccontextmanager

from database import create_db_and_tables
from routers import plants, auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="LeafLedger", version="0.0.1", lifespan=lifespan)

app.include_router(plants.router)
app.include_router(auth.router)