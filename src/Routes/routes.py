from typing import List
import uuid
from src.dependencies import AccessTokenBearer, get_current_user, RoleChecker

from fastapi.exception_handlers import http_exception_handler
from src.Routes.service import ContentService
from fastapi import APIRouter, HTTPException
from .schemas import ContentCreate, ContentModel, ContentOut
from src.db.models import Content
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_async_session
from fastapi import Depends, status
from sqlmodel import select, desc

router = APIRouter()
content_service = ContentService()
access_token_bearer = AccessTokenBearer()
role_checker = RoleChecker(allowed_roles=["user", "admin"])


@router.post(
    "/",
    response_model=ContentOut,
    dependencies=[Depends(role_checker)],
    status_code=status.HTTP_201_CREATED,
)
async def adding_elements(
    content: ContentCreate,
    session: AsyncSession = Depends(get_async_session),
    token=Depends(access_token_bearer),
):
    db_data = Content(**content.model_dump())

    session.add(db_data)
    await session.commit()
    await session.refresh(db_data)
    return content


@router.get("/", response_model=List[Content], dependencies=[Depends(role_checker)])
async def read_data(
    session: AsyncSession = Depends(get_async_session),
    token: dict = Depends(access_token_bearer),
):
    statement = select(Content).order_by(desc(Content.created_at))

    result = await session.execute(statement)

    return result.scalars().all()


@router.patch(
    "/patch/{uid}",
    dependencies=[Depends(role_checker)],
    status_code=status.HTTP_201_CREATED,
)
async def update_data(
    uid: uuid.UUID,
    new_data: ContentCreate,
    session: AsyncSession = Depends(get_async_session),
    token: dict = Depends(access_token_bearer),
):
    content = await content_service.get_content_by_uid(uid, session)

    if content is not None:
        content_update_dict = new_data.model_dump()
        print(content_update_dict)
        for k, v in content_update_dict.items():
            setattr(content, k, v)
        await session.commit()
        return content
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@router.delete(
    "delete/{uid}",
    dependencies=[Depends(role_checker)],
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_data(
    uid: uuid.UUID, session: AsyncSession = Depends(get_async_session)
):

    content = await content_service.get_content_by_uid(uid, session)

    if content is not None:
        await session.delete(content)
        await session.commit()

        return HTTPException(status_code=status.HTTP_204_NO_CONTENT)
    else:
        return {"message": "Content was not Found"}


@router.get("search/{uid}", dependencies=[Depends(role_checker)])
async def get_content_by_id(
    uid: uuid.UUID, session: AsyncSession = Depends(get_async_session)
):

    content = await content_service.get_content_by_uid(uid, session)

    if content is not None:
        return content
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="content was not found"
        )
