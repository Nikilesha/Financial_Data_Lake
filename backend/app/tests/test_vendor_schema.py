import pytest
from pydantic import ValidationError

from backend.app.schemas.vendors import VendorCreate, VendorResponse

def test_valid_vendor():
    vendor = VendorCreate(
        vendor_name="ABC",
        email="abc@gmail.com",
        phone="1234567890"
    )

    assert vendor.vendor_name == "ABC"

def test_vendor_email_required():
    with pytest.raises(ValidationError):
        VendorCreate(
            vendor_name="abc"
        )

def test_invalid_vendor_email():
    with pytest.raises(ValidationError):
        VendorCreate(
            vendor_name="ABC",
            email="invalid_one"
        )

def test_vendor_response():
    vendor = VendorResponse(
        vendor_id=1,
        vendor_nmae="ABC",
        email="abc@gmail.com",
        phone="1234567890"
    )

    assert vendor.vendor_id == 1
