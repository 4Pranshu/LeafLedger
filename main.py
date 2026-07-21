from fastapi import FastAPI
from contextlib import asynccontextmanager

from database import create_db_and_tables
from exceptions import register_exception_handlers
from routers import plants, auth, category, nursery, chat

# Import all models so SQLModel registers them for table creation
from models import plant_embedding  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="LeafLedger", version="0.1.0", lifespan=lifespan)

register_exception_handlers(app)

app.include_router(auth.router)
app.include_router(plants.router)
app.include_router(category.router)
app.include_router(nursery.router)
app.include_router(chat.router)
