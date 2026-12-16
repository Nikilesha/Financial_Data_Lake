from sqlalchemy import Integer,String,Numeric,CheckConstraint
from sqlalchemy.orm import Mapped,mapped_column
from decimal import Decimal

from backend.app.db.base import Base

class Product(Base):
    __tablename__  = "products"

    __table_args__ = (
        CheckConstraint(
            "unit_price>= 0",
            name = "check_product_unit_price"
        ),
    )

    product_id:Mapped[int] = mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    product_name:Mapped[str] = mapped_column(
        String(150),
        nullable = False
    )

    unit_price:Mapped[Decimal] = mapped_column(
        Numeric(12,2),
        nullable = False
    )
