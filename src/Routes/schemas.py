from unicodedata import category
import uuid
from pydantic import BaseModel, Field
from datetime import datetime
from src.categories.schemas import CategoriesOut


class ContentModel(BaseModel):
    uid: uuid.UUID
    title: str
    genre : str
    watched: bool
    user_id : uuid.UUID
    category_uid : uuid.UUID
    created_at: datetime
    updated_at: datetime

class ContentCreate(BaseModel):
    title : str
    genre : str
    watched : bool = Field(default=False)
    category_uid : uuid.UUID 

class ContentOut(BaseModel):
    title: str
    genre : str
    watched: bool
    category : CategoriesOut
    


