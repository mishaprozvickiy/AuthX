from pydantic import BaseModel, ConfigDict
from datetime import datetime


class STaskAdd(BaseModel):
    task: str
    description: str | None = None


class STask(STaskAdd):
    id: int
    user_id: int
    date: datetime

    model_config = ConfigDict(from_attributes=True)