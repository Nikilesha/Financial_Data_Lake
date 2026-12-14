from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict, model_validator


class InvoiceCreate(BaseModel):
    purchase_order_id:int = Field(gt=0)
    
    invoice_date:date
    
    due_date:date

    total_amount:Decimal = Field(
        gt = 0,
        max_digits=12,
        decimal_places=2
    )

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.invoice_date:
            raise ValueError("Due cannot be before invoice date")
        return self

class InvoiceUpdate(BaseModel):
    purchase_order_id:int |None = Field(default=None, gt=0)

    invoice_date:date | None = None

    due_date:date | None = None

    total_amount: Decimal | None = Field(
        default = None,
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    @model_validator(mode='after')
    def validate_dates(self):
        if(
            self.invoice_date is not None
            and self.due_date is not None
            and self.due_date < self.invoice_date
        ):
            raise ValueError("Due Cannot be before invoice date")
        return self

class InvoiceResponse(BaseModel):
    invoice_id:int
    purchase_order_id:int
    invoice_date:date
    due_date:date
    total_amount:Decimal

    model_config = ConfigDict(from_attributes=True)

