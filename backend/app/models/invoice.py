from dataclasses import dataclass
from datetime import date
from decimal import Decimal

@dataclass
class Invoice:
    invoice_id : int
    purchase_order_id: int
    invoice_date:date
    due_date:date
    total_amount:Decimal
    amount_paid:Decimal = Decimal("0.00")

    @property
    def outstanding_amount(self):
        return self.total_amount - self.amount_paid

    @property
    def status(self):
        if self.amount_paid >= self.total_amount:
            return "PAID"
        elif self.amount_paid >0:
            return "PARTIALLY PAID"
        else:
            return "NOT PAID"

    @property
    def is_overdue(self):
        return (
            date.today() > self.due_date and self.outstanding_amount > 0
        )

    
    def record_payment(self,amount:Decimal):
        if amount <= 0:
            raise ValueError("Payment must be positive")
        if amount > self.outstanding_amount:
            raise ValueError("Payment exceeds outstanding amount")

        self.amount_paid += amount