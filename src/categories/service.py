from sqlmodel import select, desc
from src.db.models import Categories
from sqlmodel.ext.asyncio.session import AsyncSession
import uuid
from fastapi import Depends, HTTPException, status

from src.db.main import get_async_session

class CatService:

    async def get_cats_by_uid(self, uid : uuid.UUID, session : AsyncSession = Depends(get_async_session)):

        stat = select(Categories).where(Categories.uid == uid)

        result = await session.execute(stat)

        return result.scalar_one_or_none()
