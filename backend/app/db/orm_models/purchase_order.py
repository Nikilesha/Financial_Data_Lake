from datetime import date

from sqlalchemy import(
    Integer,
    String,
    Date,
    ForeignKey,
    CheckConstraint
)

from sqlalchemy.orm import Mapped, mapped_column
from backend.app.db.base import Base

class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"
    __table_args__ = (
        CheckConstraint(
            "status in ('created','approved','completed','cancelled')",
            name="check_purchase_order_status"
        ),
    )

    purchase_order_id:Mapped[int] = mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    vendor_id:Mapped[int] = mapped_column(
        ForeignKey("vendors.vendor_id"),
        nullable = False
    )

    order_date:Mapped[date] = mapped_column(
        Date,
        nullable = False
    )

    status:Mapped[str] = mapped_column(
        String(30),
        nullable = False
    )
