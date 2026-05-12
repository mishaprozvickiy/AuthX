from schemas.login import SLogin
from schemas.task import STask
from models.login import LoginOrm
from models.task import TaskOrm
from database import drop_tables, create_tables
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import select, delete
from pydantic import BaseModel


class AdminRepository:
    @staticmethod
    async def _delete_table(orm: DeclarativeBase, session: AsyncSession):
        query = delete(orm)
        await session.execute(query)

    @staticmethod
    async def _get_table(orm: DeclarativeBase, schema: BaseModel, session: AsyncSession):
        query = select(orm)
        result = await session.execute(query)
        records_model = result.scalars().all()
        records = [schema.model_validate(record_model) for record_model in records_model]
        return records

    @classmethod
    async def delete_logins(cls, session: AsyncSession):
        await cls._delete_table(LoginOrm, session)
        return {"status": "ok"}

    @classmethod
    async def delete_tasks(cls, session: AsyncSession):
        await cls._delete_table(TaskOrm, session)
        return {"status": "ok"}

    @classmethod
    async def delete_all(cls):
        await drop_tables()
        await create_tables()
        return {"status": "ok"}

    @classmethod
    async def get_logins(cls, session: AsyncSession):
        logins = await cls._get_table(LoginOrm, SLogin, session)
        return logins

    @classmethod
    async def get_tasks(cls, session: AsyncSession):
        tasks = await cls._get_table(TaskOrm, STask, session)
        return tasks

    @classmethod
    async def get_all(cls, session: AsyncSession):
        tables = {
            "logins": await cls.get_logins(session),
            "tasks": await cls.get_tasks(session)
        }

        return tables