from sqlalchemy import Integer,String,ForeignKey

from sqlalchemy.orm import Mapped,mapped_column

from backend.app.db.base import Base

class User(Base):
    __tablename__ = "users"

    user_id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement = True
    )

    username:Mapped[str] = mapped_column(
        String(100),
        nullable = False
    )

    email:Mapped[str] = mapped_column(
        String(100),
        unique = True,
        nullable = False
    )

    password_hash:Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )

    role_id:Mapped[int] = mapped_column(
        ForeignKey("roles.role_id"),
        nullable = False
    )