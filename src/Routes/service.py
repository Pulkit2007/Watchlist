from sqlmodel import select, desc
from src.db.models import Content
from src.db.main import get_async_session
from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import Depends
import uuid


class ContentService:

    async def get_content_by_uid(
        self, uid: uuid.UUID, session: AsyncSession = Depends(get_async_session)
    ):
        statement = select(Content).where(Content.uid == uid)

        result = await session.execute(statement=statement)

        return result.scalar_one_or_none()


    async def get_user_content(self, user_uid : uuid.UUID, session : AsyncSession):

        statement = select(Content).where(Content.user_id == user_uid).order_by(desc(Content.created_at))

        result = await session.execute(statement)

        return result.scalars().all()

        

