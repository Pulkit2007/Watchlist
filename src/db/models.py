
from datetime import datetime
from sqlmodel import SQLModel, Field, Column
import uuid
import sqlalchemy.dialects.postgresql as pg



class Content(SQLModel, table =True):
    __tablename__ : str = "content"
    uid: uuid.UUID = Field(
        sa_column=Column(pg.UUID, nullable=False, primary_key=True, default=uuid.uuid4)
    )
    title : str
    watched : bool 
    created_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default = datetime.now))
    updated_at : datetime = Field(sa_column=Column(pg.TIMESTAMP, default = datetime.now))

