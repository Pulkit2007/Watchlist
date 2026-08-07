from datetime import timedelta
import uuid
from src.dependencies import AccessTokenBearer, get_current_user
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from sqlmodel.ext.asyncio.session import AsyncSession
from src.auth.schemas import UserModel, UserResponse, UserLogin, UserCreate
from src.auth.service import UserService
from src.db.main import get_async_session
from src.utils import create_access_token, verify_password
from src.db.models import User

user_router = APIRouter()
user_service = UserService()

REFRESH_TOKEN_EXPIRY = 2

@user_router.get("/me", response_model=UserResponse)
async def get_user(user = Depends(get_current_user)):

    return user

@user_router.post(
    "/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
async def singup_function(
    user_data: UserCreate, session: AsyncSession = Depends(get_async_session)
):
    email = user_data.email
    password = user_data.password

    if await user_service.user_exist(email, session):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="User already exists"
        )

    new_user = await user_service.create_new_user(user_data, session)

    return new_user


@user_router.post("/login")
async def user_login(
    user: UserLogin, session: AsyncSession = Depends(get_async_session)
):
    email = user.email
    password = user.password

    user_data = await user_service.get_user_by_email(email, session)

    if user_data is not None:
        password_valid = verify_password(password, user_data.password)

        if password_valid:
            access_token = create_access_token(
                user_data={
                    "email": user_data.email,
                    "user_uid": str(user_data.uid),
                    "role": user_data.role,
                }
            )
            refresh_token = create_access_token(
                user_data={"email": user_data.email, "user_uid": str(user_data.uid)},
                refresh=True,
                expiry=timedelta(days=REFRESH_TOKEN_EXPIRY),
            )

            return JSONResponse(
                content={
                    "message": "Login Successfull",
                    "access_token": access_token,
                    "refresh_token": refresh_token,
                }
            )

@user_router.get("/users/content", response_model=UserResponse)
async def get_user_content( session : AsyncSession = Depends(get_async_session), current_user = Depends(get_current_user)):

    return current_user

    