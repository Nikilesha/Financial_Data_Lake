from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.base import Base

class Vendor(Base):
    __tablename__ = "vendors"

    vendor_id:Mapped[int] = mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    vendor_name:Mapped[str] = mapped_column(
        String(150),
        nullable = False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable = False
    )

    phone:Mapped[str|None] = mapped_column(
        String(20),
        nullable = True
    )

    