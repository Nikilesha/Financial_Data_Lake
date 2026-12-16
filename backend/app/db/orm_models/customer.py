from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.base import Base

class Customer(Base):
    __tablename__ ="customers"
    customer_id:Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement = True
    )

    customer_name:Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    email:Mapped[str | None] = mapped_column(
        String(255),
        unique=True,
        nullable = True
    )

    phone:Mapped[str| None] =mapped_column(
        String(20),
        nullable=True
    )

    