from decimal import Decimal
from backend.app.core.exceptions import InvalidPaymentError


def calculateFinance(total_amount:float,paid_amount:float) -> Decimal:
    if total_amount <0 or paid_amount <0:
        raise ValueError("Amounts cannot be negative")

    if paid_amount > total_amount:
        raise InvalidPaymentError("Payment cannot be negative")
    
    return total_amount - paid_amount

result = calculateFinance(Decimal("50000"),Decimal("10000"))

print(result)