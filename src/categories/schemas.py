from datetime import datetime
import uuid
from pydantic import BaseModel, Field
from typing import List


class CategoriesModel(BaseModel):
    uid: uuid.UUID
    name: str 
    about: str
    created_at: datetime
    updated_at: datetime


class CategoriesCreate(BaseModel):
  
    name: str
    about: str

class CategoriesOut(CategoriesCreate):
    uid : uuid.UUID
    created_at : datetime
    updated_at : datetime




