import pytest
from pydantic import ValidationError


from backend.app.schemas.customer import CustomerCreate, CustomerResponse

def test_valid_customer():
    customer = CustomerCreate(
        customer_name="Arun",
        email="xyz@gmail.com",
        phone="123456789"
    )

    assert customer.customer_name == "Arun"

def test_valid_email():
    with pytest.raises(ValidationError):
        customer = CustomerCreate(
            customer_name= "Arun",
            email="xyzgmail",
        )

def test_customer_name_required():
    with pytest.raises(ValidationError):
        customer = CustomerCreate(
            email="arun@gmail.com"
        )

def test_customer_response():
    customer=  CustomerResponse(
        customer_id=1,
        customer_name = "Arun Kumar",
        email="arun@gmail.com",
        phone="123456789"
    )

    assert customer.customer_id == 1