from decimal import Decimal
from sqlalchemy import (
    Integer,
    Numeric,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint
)

from sqlalchemy.orm import Mapped,mapped_column

from backend.app.db.base import Base

class InvoiceItem(Base):
    __tablename__ = "invoice_items"
    __table_args__ = (
        CheckConstraint(
            "quantity > 0",
            name = "check_invoice_item_quantity"
        ),
        CheckConstraint(
            "unit_price>=0",
            name="check_invoice_item_unit_price"
        ),
        UniqueConstraint(
            "invoice_id",
            "product_id",
            name = "unique_product_invoice"
        ),

    )

    invoice_items_id: Mapped[int] = mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    invoice_id: Mapped[int] = mapped_column(
        ForeignKey("invoices.invoice_id"),
        nullable = False
    )

    product_id:Mapped[int] = mapped_column(
        ForeignKey("products.product_id"),
        nullable = False
    )

    quantity:Mapped[int] = mapped_column(
        Integer,
        nullable = False
    )
    unit_price:Mapped[Decimal] = mapped_column(
        Numeric(12,2),
        nullable = False
    )

    


