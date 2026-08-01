import uuid
from pydantic import BaseModel
from datetime import datetime


class ContentModel(BaseModel):
    uid: uuid.UUID
    title: str
    genre : str
    watched: bool
    created_at: datetime
    updated_at: datetime

class ContentCreate(BaseModel):
    title : str
    genre : str
    watched : bool

class ContentOut(BaseModel):
    title: str
    genre : str
    watched: bool
