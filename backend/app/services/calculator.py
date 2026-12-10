from decimal import Decimal
from backend.app.core.exceptions import InvalidPaymentError


def calculateFinance(total_amount:Decimal,paid_amount:Decimal) -> Decimal:
    if total_amount <0 or paid_amount <0:
        raise ValueError("Amounts cannot be negative")

    if paid_amount > total_amount:
        raise InvalidPaymentError("Payment cannot be negative")
    
    return total_amount - paid_amount
