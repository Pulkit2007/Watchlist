import uuid
from pydantic import BaseModel, Field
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
    watched : bool = Field(default=False)

class ContentOut(BaseModel):
    title: str
    genre : str
    watched: bool

