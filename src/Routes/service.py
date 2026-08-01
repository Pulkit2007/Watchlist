from sqlmodel import select
from src.db.models import Content
from src.db.main import get_async_session
from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import Depends
import uuid


class ContentService:
    def __init__(self, session: AsyncSession = Depends(get_async_session)):
        self.session = session 

    async def get_content_by_uid(
        self, uid: uuid.UUID, session: AsyncSession = Depends(get_async_session)
    ):
        statement = select(Content).where(Content.uid == uid)

        result = await session.execute(statement=statement)

        return result.scalar_one_or_none()
