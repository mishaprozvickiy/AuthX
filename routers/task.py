from repositories.task import TaskRepository
from services.auth import security
from schemas.task import STask, STaskAdd
from database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from authx import TokenPayload
from fastapi import APIRouter, Depends

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get("/get/one")
async def get_task(
        id_: int,
        token_payload: TokenPayload = Depends(security.access_token_required),
        session: AsyncSession = Depends(get_session)
) -> STask:
    user_id = token_payload.sub
    task = await TaskRepository.get_one(id_, user_id, session)
    return task

@router.post("/get/all")
async def get_tasks(
        token_payload: TokenPayload = Depends(security.access_token_required),
        session: AsyncSession = Depends(get_session)
) -> list[STask]:
    user_id = token_payload.sub
    tasks = await TaskRepository.get_all(user_id, session)
    return tasks

@router.post("/add/one")
async def add_task(
        task: Annotated[STaskAdd, Depends()],
        token_payload: TokenPayload = Depends(security.access_token_required),
        session: AsyncSession = Depends(get_session)
) -> dict:
    user_id = token_payload.sub
    response = await TaskRepository.add_one(task, user_id, session)
    return response

@router.post("/delete/one")
async def delete_task(
        id_: int,
        token_payload: TokenPayload = Depends(security.access_token_required),
        session: AsyncSession = Depends(get_session)
) -> dict:
    response = await TaskRepository.delete_one(id_, session)
    return response

@router.post("/delete/all")
async def delete_tasks(
        token_payload: TokenPayload = Depends(security.access_token_required),
        session: AsyncSession = Depends(get_session)
) -> dict:
    response = await TaskRepository.delete_all(session)
    return response