from pydantic import BaseModel, ConfigDict


class SLoginGet(BaseModel):
    username: str
    password: str


class SLogin(SLoginGet):
    id: int

    model_config = ConfigDict(from_attributes=True)