from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from app.core.settings import settings
from typing import Annotated
from fastapi import Depends

engine = create_async_engine(url=settings.DATABASE_URL, echo=True)

async_session_factory = async_sessionmaker(bind=engine, expire_on_commit=False)

async def get_db():
    async with async_session_factory() as session:
        yield session

class Base(DeclarativeBase):
    pass

SessionDep = Annotated[AsyncSession, Depends(get_db)]
