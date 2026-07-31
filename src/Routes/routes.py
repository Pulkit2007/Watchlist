from typing import List
import uuid

from fastapi import APIRouter
from .schemas import ContentCreate, ContentModel, ContentOut
from src.db.models import Content
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_async_session
from fastapi import Depends
from sqlmodel import select, desc

router = APIRouter()


@router.post("/", response_model=ContentOut)
async def adding_elements(
    content: ContentCreate, session: AsyncSession = Depends(get_async_session)
):
    db_data = Content(**content.model_dump())

    session.add(db_data)
    await session.commit()
    await session.refresh(db_data)
    return content


@router.get("/", response_model=List[Content])
async def read_data(session: AsyncSession = Depends(get_async_session)):
    statement = select(Content).order_by(desc(Content.created_at))

    result = await session.execute(statement)

    return result.scalars().all()


@router.patch("/{uid}")
async def update_data(
    uid: uuid.UUID,
    new_data: ContentCreate,
    session: AsyncSession = Depends(get_async_session),
):
    pass


@router.delete("/")
async def delete_data():
    pass
