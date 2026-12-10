from datetime import date
from decimal import Decimal
import pytest

from backend.app.models.invoice import Invoice

def make_invoice():
    return Invoice(
        invoice_id = 1,
        purchase_order_id = 101,
        invoice_date = date(2026,12,1),
        due_date=date(2026,12,15),
        total_amount=Decimal("500000.00")
        
    )


def test_initial_invoice_state():
    invoice =make_invoice()

    assert invoice.outstanding_amount == Decimal("500000.00")
    assert invoice.status == "NOT PAID"

def test_partial_payment_updates_outstanding():
    invoice = make_invoice()

    invoice.record_payment(Decimal("200000.00"))

    assert invoice.status == "PARTIALLY PAID"
    assert invoice.outstanding_amount == Decimal("300000.00")

def test_full_payment_clears_outstanding():
    invoice = make_invoice()

    invoice.record_payment(Decimal("200000.00"))
    invoice.record_payment(Decimal("300000.00"))

    assert invoice.status == "PAID"
    assert invoice.outstanding_amount == Decimal("0.00")

def test_payment_cannot_exceed_outstanding():
    invoice = make_invoice()

    with pytest.raises(ValueError, match="Payment exceeds outstanding amount"):
        invoice.record_payment(Decimal("600000.00"))

def test_payment_must_be_positive():
    invoice = make_invoice()

    with pytest.raises(ValueError, match="Payment must be positive"):
        invoice.record_payment(Decimal("0.00"))