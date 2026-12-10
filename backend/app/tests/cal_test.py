from decimal import Decimal

import pytest

from backend.app.core.exceptions import InvalidPaymentError
from backend.app.services.calculator import (
    calculateFinance
)


def test_calculate_outstanding():

    result = calculateFinance(
        Decimal("50000.00"),
        Decimal("20000.00")
    )

    assert result == Decimal("30000.00")


def test_payment_cannot_exceed_purchase():

    with pytest.raises(InvalidPaymentError):

        calculateFinance(
            Decimal("50000.00"),
            Decimal("60000.00")
        )

def test_amount_cannot_be_negative():
    with pytest.raises(ValueError,match="Amounts cannot be negative"):
        calculateFinance(
            Decimal("50000.00"),
            Decimal("-1000.00")
        )