from sqlalchemy import (
    Integer,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint
)

from sqlalchemy.orm import Mapped,mapped_column
from backend.app.db.base import Base

class PurchaseOrderItem(Base):
    __tablename__ = "purchase_order_items"

    __table_args__ = (
        CheckConstraint(
            "quantity>0",
            name="check_purchase_order_items_quantity"
        ),
        UniqueConstraint(
            "purchase_order_id",
            "product_id",
            name="unique_purchase_order_product"
        ),
    )

    purchase_order_item_id:Mapped[int] = mapped_column(
        Integer,
        primary_key = True,
        autoincrement = True
    )

    purchase_order_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_orders.purchase_order_id"),
        nullable= False
    )

    product_id:Mapped[int] = mapped_column(
        ForeignKey("products.product_id"),
        nullable = False
    )

    quantity:Mapped[int] = mapped_column(
        Integer,
        nullable = False
    )

    