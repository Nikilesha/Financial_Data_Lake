import pytest
from datetime import date
from decimal import Decimal
from pydantic import ValidationError

from backend.app.schemas.invoice import InvoiceCreate, InvoiceResponse

def test_valid_invoice():
    invoice = InvoiceCreate(
        purchase_order_id = 1,
        invoice_date=date(2026,12,10),
        due_date=date(2026,12,20),
        total_amount = Decimal("15000.00")
    )

    assert invoice.total_amount == Decimal("15000.00")

def test_purchase_order_id_be_positive():
    with pytest.raises(ValidationError):
        InvoiceCreate(
            purchase_order_id = 0,
            invoice_date=date(2026,12,10),
            due_date=date(2026,12,20),
            total_amount = Decimal("15000.00")
        )

def test_invoice_amount_must_be_positive():
    with pytest.raises(ValidationError):
        InvoiceCreate(
            purchase_order_id=1,
            invoice_date=date(2026,12,10),
            due_date=date(2026,12,20),
            total_amount = Decimal("0.00")
        )

def test_due_date_cannot_be_before_invoice_date():
    with pytest.raises(ValidationError):
        InvoiceCreate(
            purchase_order_id = 1,
            invoice_date=date(2026,12,20),
            due_date=date(2026,12,10),
            total_amount = Decimal("15000.00")
        )

def test_invoice_response():
    invoice = InvoiceResponse(
        invoice_id=1,
        purchase_order_id=1,
        invoice_date=date(2026,12,10),
        due_date=date(2026,12,20),
        total_amount = Decimal("15000.00")
    )

    assert invoice.invoice_id == 1