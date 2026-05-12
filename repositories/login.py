from schemas.login import SLogin, SLoginGet
from models.login import LoginOrm
from services.auth import security
from config import USERNAME_EXISTS_EXCEPTION, CREDS_EXCEPTION
from settings import settings
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Response
from sqlalchemy import select
import bcrypt


class LoginRepository:
    @classmethod
    async def register(
            cls,
            credentials: SLoginGet,
            session: AsyncSession
    ) -> dict:
        # TODO: при регистрации должна происходить авторизация + невозможность регистрации, если авторизован
        query = select(LoginOrm).where(LoginOrm.username == credentials.username)
        result = await session.execute(query)
        user_model = result.scalars().one_or_none()

        if user_model is not None:
            raise USERNAME_EXISTS_EXCEPTION

        hashed_password = bcrypt.hashpw(credentials.password.encode(), bcrypt.gensalt())
        credentials.password = hashed_password.decode()

        creds_json = credentials.model_dump()
        user_model = LoginOrm(**creds_json)

        session.add(user_model)
        await session.commit()

        return {"status": "ok"}

    @classmethod
    async def login(
            cls,
            credentials: SLoginGet,
            response: Response,
            session: AsyncSession
    ) -> dict:
        if credentials.username == settings.admin_username and credentials.password == settings.admin_password:
            data = {"role": "admin"}

            access_token = security.create_access_token(uid="0", data=data)
            refresh_token = security.create_refresh_token(uid="0", data=data)

            security.set_access_cookies(access_token, response)
            security.set_refresh_cookies(refresh_token, response)

            return {"status": "ok"}

        # TODO: проверка, есть ли уже куки access и refresh токенов, если да, то raise
        query = select(LoginOrm).where(LoginOrm.username == credentials.username)
        result = await session.execute(query)
        user_model = result.scalars().one_or_none()

        if user_model is None:
            raise CREDS_EXCEPTION

        user = SLogin.model_validate(user_model)

        if bcrypt.checkpw(credentials.password.encode(), user.password.encode()):
            user_id = str(user.id)

            access_token = security.create_access_token(uid=user_id)
            refresh_token = security.create_refresh_token(uid=user_id)

            security.set_access_cookies(access_token, response)
            security.set_refresh_cookies(refresh_token, response)

            return {"status": "ok"}

        raise CREDS_EXCEPTION

    @classmethod
    async def logout(cls, response: Response) -> dict:
        security.unset_access_cookies(response)
        security.unset_refresh_cookies(response)
        return {"status": "ok"}