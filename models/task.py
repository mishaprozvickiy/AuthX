from database import Model
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime
from datetime import datetime


class TaskOrm(Model):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int]
    task: Mapped[str]
    description: Mapped[str | None]
    date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)