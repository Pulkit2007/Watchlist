from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from src.auth.schemas import UserModel, UserResponse
from src.auth.service import UserService
from src.db.main import get_async_session


user_router = APIRouter()
user_service = UserService()


@user_router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def singup_function(
    user_data: UserModel, session: AsyncSession = Depends(get_async_session)
):
    email = user_data.email
    password = user_data.password

    if await user_service.user_exist(email, session):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User already exists")

    new_user = user_service.create_new_user(user_data, session)

    return new_user
