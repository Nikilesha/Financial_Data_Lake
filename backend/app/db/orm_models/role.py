from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.base import Base

class Role(Base):
    __tablename__ = "roles"

    role_id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement = True
    )

    role_name:Mapped[str] = mapped_column(
        String(80),
        unique=True,
        nullable = False
    )

