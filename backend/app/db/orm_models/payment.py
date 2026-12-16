from datetime import date
from decimal import Decimal

from sqlalchemy import(
    Integer,
    Date,
    Numeric,
    String,
    ForeignKey,
    CheckConstraint
)

from sqlalchemy.orm import Mapped,mapped_column
from backend.app.db.base import Base

class Payment(Base):
    __tablename__ = "payments"
    __table_args__ = (
        CheckConstraint(
            "amount > 0",
            name="check_constraint_amount"
        ),
    )

    payment_id:Mapped[int] = mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    invoice_id:Mapped[int] = mapped_column(
        ForeignKey("invoices.invoice_id"),
        nullable = False
    )

    payment_date:Mapped[date] = mapped_column(
        Date,
        nullable = False
    )

    amount:Mapped[Decimal] = mapped_column(
        Numeric(12,2),
        nullable = False
    )

    payment_method:Mapped[str|None] = mapped_column(
        String(30),
        nullable = True
    )

