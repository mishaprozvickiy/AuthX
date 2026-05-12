from services.auth import security
from repositories.admin import AdminRepository
from schemas.login import SLogin
from schemas.task import STask
from database import get_session
from config import FORBIDDEN_EXCEPTION
from authx import TokenPayload
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends
from typing import Any

router = APIRouter(prefix="/admin", tags=["Admin"])

async def admin_required(payload: TokenPayload = Depends(security.access_token_required)):
    role = payload.model_dump().get("role")

    if role != "admin":
        raise FORBIDDEN_EXCEPTION

    return payload

@router.post("/delete/logins")
async def delete_logins(
        payload: TokenPayload = Depends(admin_required),
        session: AsyncSession = Depends(get_session)
) -> dict:
    response = await AdminRepository.delete_logins(session)
    return response

@router.post("/delete/tasks")
async def delete_tasks(
        payload: TokenPayload = Depends(admin_required),
        session: AsyncSession = Depends(get_session)
) -> dict:
    response = await AdminRepository.delete_tasks(session)
    return response

@router.post("/delete/all")
async def delete_all(payload: TokenPayload = Depends(admin_required)) -> dict:
    response = await AdminRepository.delete_all()
    return response

@router.get("/get/logins")
async def get_logins(
        payload: TokenPayload = Depends(admin_required),
        session: AsyncSession = Depends(get_session)
) -> list[SLogin]:
    logins = await AdminRepository.get_logins(session)
    return logins

@router.get("/get/tasks")
async def get_tasks(
        payload: TokenPayload = Depends(admin_required),
        session: AsyncSession = Depends(get_session)
) -> list[STask]:
    tasks = await AdminRepository.get_tasks(session)
    return tasks

@router.get("/get/all")
async def get_all(
        payload: TokenPayload = Depends(admin_required),
        session: AsyncSession = Depends(get_session)
) -> dict[str, Any]:
    tables = await AdminRepository.get_all(session)
    return tables