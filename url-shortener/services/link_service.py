import secrets
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import LinkDB

async def create_shortlink_service(original_url: str, db: AsyncSession):
    short_code = secrets.token_urlsafe(6)
    link = LinkDB(original_url=original_url, short_url=short_code)
    db.add(link)
    await db.commit()
    await db.refresh(link)
    return link 

async def get_links_by_short_url_service(short_url: str, db: AsyncSession):
    query = select(LinkDB).filter(LinkDB.short_url == short_url)
    result = await db.execute(query)
    db_link = result.scalar_one_or_none()
    if not db_link:
        raise HTTPException(status_code=404, detail = "Link not found")
    db_link.clicks += 1
    await db.commit()
    await db.refresh(db_link)
    return db_link

async def get_links_stats_service(short_url:str, db: AsyncSession):
    query = select(LinkDB).filter(LinkDB.short_url == short_url)
    result = await db.execute(query)
    db_link = result.scalar_one_or_none()
    if not db_link:
        raise HTTPException(status_code=404, detail = "Link not found")
    return db_link

async def health_check_service():
    return {"status": "ok"}