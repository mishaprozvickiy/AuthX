from database import Model
from sqlalchemy.orm import Mapped, mapped_column


class LoginOrm(Model):
    __tablename__ = "logins"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str]
    password: Mapped[str]