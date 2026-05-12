from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

engine = create_async_engine("sqlite+aiosqlite:///tasks.db")
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


class Model(DeclarativeBase):
    ...


async def get_session():
    async with async_session_maker() as session:
        yield session

async def create_tables():
    async with engine.begin() as connection:
        await connection.run_sync(Model.metadata.create_all)

async def drop_tables():
    async with engine.begin() as connection:
        await connection.run_sync(Model.metadata.drop_all)