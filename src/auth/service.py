from sqlmodel import select
from src.auth.schemas import UserModel
from src.db.main import get_async_session
from src.db.models import User
from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from src.utils import hash_password


class UserService:
    async def get_user_by_email(
        self, email: str, session: AsyncSession = Depends(get_async_session)
    ):
        statement = select(User).where(User.email == email)

        result = await session.execute(statement)

        return result.scalar_one_or_none()

    async def user_exist(
        self, email: str, session: AsyncSession = Depends(get_async_session)
    ):
        user_exist = await self.get_user_by_email(email, session)

        return user_exist is not None

    async def create_new_user(
        self, user_data: UserModel, session: AsyncSession = Depends(get_async_session)
    ):

        user_data_dict = user_data.model_dump()
        new_user = User(**(user_data_dict))

        new_user.password = hash_password(user_data_dict["password"])
        new_user.role = "user"

        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user
