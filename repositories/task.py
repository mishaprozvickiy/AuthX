from schemas.task import STask, STaskAdd
from models.task import TaskOrm
from config import RECORD_NOT_FOUND_EXCEPTION
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete


class TaskRepository:
    @classmethod
    async def get_one(
            cls,
            id_: int,
            user_id: int,
            session: AsyncSession
    ) -> STask:
        query = select(TaskOrm).where(TaskOrm.id == id_, TaskOrm.user_id == user_id)
        result = await session.execute(query)
        task_model = result.scalars().one_or_none()

        if task_model is None:
            raise RECORD_NOT_FOUND_EXCEPTION

        task = STask.model_validate(task_model)
        return task

    @classmethod
    async def get_all(
            cls,
            user_id: int,
            session: AsyncSession
    ) -> list[STask]:
        query = select(TaskOrm).where(TaskOrm.user_id == user_id)
        result = await session.execute(query)
        tasks_model = result.scalars().all()
        tasks = [STask.model_validate(task_model) for task_model in tasks_model]
        return tasks

    @classmethod
    async def add_one(
            cls,
            task: STaskAdd,
            user_id: int,
            session: AsyncSession
    ) -> dict:
        task_json = task.model_dump()
        task_model = TaskOrm(**task_json, user_id=user_id)
        session.add(task_model)
        await session.commit()
        return {"status": "ok"}

    @classmethod
    async def delete_one(
            cls,
            id_,
            session: AsyncSession
    ) -> dict:
        query = delete(TaskOrm).where(TaskOrm.id == id_)
        await session.execute(query)
        await session.commit()
        return {"status": "ok"}

    @classmethod
    async def delete_all(
            cls,
            session: AsyncSession
    ) -> dict:
        query = delete(TaskOrm)
        await session.execute(query)
        await session.commit()
        return {"status": "ok"}