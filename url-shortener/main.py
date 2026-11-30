from fastapi import FastAPI
from routers import links
from database import engine, Base
from models import LinkCreate, LinkResponse, LinkDB

async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose() 

app = FastAPI(lifespan=lifespan)

app.include_router(links.router)