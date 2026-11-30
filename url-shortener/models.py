from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime, timezone
from pydantic import BaseModel

class LinkDB(Base):
    __tablename__ = "links"
    id = Column(Integer, primary_key=True, index=True)
    original_url = Column(String, nullable=False)
    short_url = Column(String, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    clicks  = Column(Integer, default = 0)

class LinkCreate(BaseModel):
    original_url: str

class LinkResponse(BaseModel):
    id: int
    original_url: str
    short_url: str
    clicks: int
    created_at: datetime

    class Config:
        from_attributes = True