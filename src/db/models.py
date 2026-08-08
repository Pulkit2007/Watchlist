from datetime import datetime
from http.cookies import BaseCookie
from sqlmodel import Relationship, SQLModel, Field, Column
import uuid
import sqlalchemy.dialects.postgresql as pg
import sqlmodel


class Content(SQLModel, table=True):
    __tablename__: str = "content"
    uid: uuid.UUID = Field(
        sa_column=Column(pg.UUID, nullable=False, primary_key=True, default=uuid.uuid4)
    )
    title: str
    genre: str
    watched: bool = Field(default=False)
    user_id : uuid.UUID = Field(foreign_key="users.uid")
    user : "User"= Relationship(back_populates='contents', sa_relationship_kwargs={"lazy" : "joined"})
    category_uid : uuid.UUID = Field(foreign_key="categories.uid")
    category : "Categories" = Relationship(back_populates='contents', sa_relationship_kwargs={"lazy": "joined"})
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))


class User(SQLModel, table=True):
    __tablename__: str = "users"
    uid: uuid.UUID = Field(
        sa_column=Column(pg.UUID, nullable=False, primary_key=True, default=uuid.uuid4)
    )
    email: str = Field(unique=True)
    password: str
    about: str
    role: str
    contents : list['Content']= Relationship(back_populates='user', sa_relationship_kwargs={'lazy': 'selectin'})
    is_verified: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))


class Categories(SQLModel, table = True):
    __tablename__ : str = "categories"
    uid: uuid.UUID = Field(
        sa_column=Column(pg.UUID, nullable=False, primary_key=True, default=uuid.uuid4)
    ) 
    contents : list['Content'] = Relationship(back_populates='category', sa_relationship_kwargs={'lazy': 'selectin'})
    name : str = Field(unique=True, nullable= False)
    about : str
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    
    