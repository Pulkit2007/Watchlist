from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,  # Modern SQLAlchemy 2.0 helper
    create_async_engine,
)
from src.config import Config
from sqlmodel import SQLModel

DATABASE_URL = Config.DATABASE_URL
engine = create_async_engine(DATABASE_URL, echo=True)


async_session_maker = async_sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)


async def get_async_session():
    async with async_session_maker() as session:
        yield session


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
