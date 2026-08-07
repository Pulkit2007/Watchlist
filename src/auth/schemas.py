from datetime import datetime
import uuid
from typing import List
from pydantic import BaseModel, Field
from src.Routes.schemas import ContentOut


class UserModel(BaseModel):
    uid : uuid.UUID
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



class UserCreate(BaseModel):
    email : str
    password : str
    about : str


class UserLogin(BaseModel):
    email : str
    password : str
    