from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from models import LinkDB, LinkCreate, LinkResponse
from database import get_db
from services.link_service import create_shortlink_service, get_links_by_short_url_service, get_links_stats_service, health_check_service

router = APIRouter()

@router.post("/links", response_model=LinkResponse)
async def create_shortlink(link: LinkCreate, db: AsyncSession = Depends(get_db)):
    return await create_shortlink_service(link.original_url, db)

@router.get("/links/{short_url}/stats", response_model = LinkResponse)
async def get_links_stats(short_url: str, db: AsyncSession = Depends(get_db)):
    link = await get_links_stats_service(short_url, db)
    return link

@router.get("/links/{short_url}/info")
async def get_links_by_short_url(short_url: str, db: AsyncSession = Depends(get_db)):
    link = await get_links_by_short_url_service(short_url, db)
    return link

@router.get("/health")
async def health_check():
    return await health_check_service()

@router.get("/{short_url}")
async def redirect_to_original(short_url: str, db: AsyncSession = Depends(get_db)):
    link = await get_links_by_short_url_service(short_url, db)
    return RedirectResponse(url=link.original_url, status_code=307)


