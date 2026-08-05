from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPBearer
from fastapi.security.http import HTTPAuthorizationCredentials
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_async_session
from src.utils import decode_token
from src.auth.service import UserService
from src.db.models import User
from typing import List, Any

user_service = UserService()


class TokenBearer(HTTPBearer):
    def __init__(self, auto_error=True):
        super().__init__(auto_error=auto_error)

    async def __call__(
        self, request: Request
    ) -> HTTPAuthorizationCredentials | dict | None:

        creds = await super().__call__(request)

        token = creds.credentials

        token_data = decode_token(token)

        if not self.token_valid(token_data):
            raise Exception("Token is Invalid")

        self.verifY_access_token(token_data)

        return token_data

    def token_valid(self, token_data):
        return token_data is not None

    def verifY_access_token(self, token_data):
        raise NotImplementedError("Pls Implement this method in child classes")


class AccessTokenBearer(TokenBearer):
    def verifY_access_token(self, token_data: dict) -> None:
        if token_data and token_data["refresh"]:
            raise Exception("Pls Provide a valid access token")


class RefreshTokenBearer(TokenBearer):
    def verifY_access_token(self, token_data: dict) -> None:
        if token_data and not token_data["refresh"]:
            raise Exception("Pls Provide a valid refresh token")


async def get_current_user(
    token_details: dict = Depends(AccessTokenBearer()),
    session: AsyncSession = Depends(get_async_session),
):

    user_email = token_details["user"]["email"]

    user = await user_service.get_user_by_email(user_email, session)

    return user


class RoleChecker:
    def __init__(self, allowed_roles: List[str]) -> None:
        self.allowed_roles = allowed_roles

    def __call__(self, current_user: User = Depends(get_current_user)) -> Any:
        if current_user.role in self.allowed_roles:
            return True

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not allowed to perform this task !",
        )
