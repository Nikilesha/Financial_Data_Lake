from decimal import Decimal

import pytest

from backend.app.core.exceptions import InvalidPaymentError
from backend.app.services.calculator import (
    calculateFinance
)


def test_calculate_outstanding():

    result = calculateFinance(
        Decimal("50000"),
        Decimal("20000")
    )

    assert result == Decimal("30000")


def test_payment_cannot_exceed_purchase():

    with pytest.raises(InvalidPaymentError):

        calculateFinance(
            Decimal("50000"),
            Decimal("60000")
        )
