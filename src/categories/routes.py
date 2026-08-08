import uuid
from src.categories.service import CatService
from fastapi import APIRouter, Depends, HTTPException, status
from src.db.main import get_async_session
from src.categories.schemas import CategoriesModel, CategoriesCreate, CategoriesOut
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select, desc
from src.db.models import Categories
from typing import List

from src.dependencies import AccessTokenBearer, get_current_user

cat_service = CatService()
categories_router = APIRouter()


@categories_router.post(
    "/create",
    response_model=CategoriesOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_categories(
    category: CategoriesCreate,
    session: AsyncSession = Depends(get_async_session),
    token=Depends(AccessTokenBearer()),
    current_user = Depends(get_current_user)
):

    data = Categories(**(category.model_dump()))

    session.add(data)
    await session.commit()
    await session.refresh(data)
    return data


@categories_router.get("/all", response_model=List[CategoriesOut])
async def get_all_cats(session: AsyncSession = Depends(get_async_session)):

    stat = select(Categories).order_by(desc(Categories.created_at))
    result = await session.execute(stat)
    return result.scalars().all()


@categories_router.delete(
    "/delete/{uid}", status_code=status.HTTP_204_NO_CONTENT
)
async def delete(uid: uuid.UUID, session: AsyncSession = Depends(get_async_session)):

    data = await cat_service.get_cats_by_uid(uid, session)
    print(data)

    if data is not None:
        await session.delete(data)
        await session.commit()

        return HTTPException(status_code=status.HTTP_204_NO_CONTENT)
    else:
        return {"message": f"Category with {uid} was no found"}


@categories_router.patch("/patch/{uid}")
async def update_categories(
    uid: uuid.UUID,
    update_body: CategoriesCreate,
    session: AsyncSession = Depends(get_async_session),
):

    data = await cat_service.get_cats_by_uid(uid, session)

    if data is not None:
        cat_update_dict = update_body.model_dump()

        for k, v in cat_update_dict.items():
            setattr(data, k, v)
        await session.commit()
        return data

    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)


@categories_router.get("/search/{uid}")
async def search_categories(
    uid: uuid.UUID, session: AsyncSession = Depends(get_async_session)
):

    data = await cat_service.get_cats_by_uid(uid, session)

    if data:
        return data

    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
