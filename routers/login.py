from repositories.login import LoginRepository
from services.auth import AuthService, security
from schemas.login import SLoginGet
from database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Response, Depends
from typing import Annotated
from authx import TokenPayload

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def register(
        credentials: Annotated[SLoginGet, Depends()],
        response: Response,
        session: AsyncSession = Depends(get_session)
) -> dict:
    result = await LoginRepository.register(credentials, response, session)
    return result

@router.post("/login")
async def login(
        credentials: Annotated[SLoginGet, Depends()],
        response: Response,
        session: AsyncSession = Depends(get_session)
) -> dict:
    result = await LoginRepository.login(credentials, response, session)
    return result

@router.post("/logout")
async def logout(response: Response,) -> dict:
    result = await LoginRepository.logout(response)
    return result

@router.post("/refresh")
async def refresh(
        response: Response,
        token_payload: TokenPayload = Depends(security.refresh_token_required)
) -> dict:
    user_id = token_payload.sub
    new_access_token = AuthService.refresh_access_token(user_id)
    security.set_access_cookies(new_access_token, response)
    return {"status": "ok"}