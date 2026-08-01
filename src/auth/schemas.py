from datetime import datetime

from pydantic import BaseModel, Field


class UserModel(BaseModel):
    email : str = Field(max_length=25)
    password : str = Field(max_length=8)
    about : str = Field(max_length=300)
    role : str = Field (default="user")
    is_verified : bool = False
    created_at : datetime 
    updated_at : datetime

class UserResponse(BaseModel):
    email : str
    about : str
    role : str
    created_at : datetime
    updated_at : datetime