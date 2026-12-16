from datetime import date
from decimal import Decimal

from sqlalchemy import(
    Integer,
    Date,
    Numeric,
    ForeignKey,
    CheckConstraint
)

from sqlalchemy.orm import Mapped,mapped_column
from backend.app.db.base import Base

class Invoice(Base):
    __tablename__ = "invoices"
    __table_args__ = (
        CheckConstraint(
            "total_amount>0",
            name="check_invoice_total_amount"
        ),
        CheckConstraint(
            "due_date>= invoice_date",
            name="check_invoice_due_date"
        ),

    )

    invoice_id:Mapped[int]=mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    purchase_order_id:Mapped[int] = mapped_column(
        ForeignKey("purchase_orders.purchase_order_id"),
        nullable = False
    )

    invoice_date: Mapped[date] = mapped_column(
        Date,
        nullable = False
    )

    due_date: Mapped[date] = mapped_column(
        Date,
        nullable= False
    )

    total_amount:Mapped[Decimal] = mapped_column(
        Numeric(12,2),
        nullable = False

    )
    