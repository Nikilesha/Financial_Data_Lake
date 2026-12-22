from fastapi import APIRouter, Depends, status, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from sqlalchemy import select

from app.db.session import get_db
from app.db.orm_models import Customer
from app.schemas.customer import CustomerCreate,CustomerResponse, CustomerUpdate

from typing import Literal

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

# return all the customers
@router.get(
        "/",
        response_model = list[CustomerResponse]
)
def get_customers(
    skip:int = Query(default=0,ge=0),
    limit:int = Query(default=10,ge=1,le=100),
    sort_by: Literal["customer_id","customer_name"] = "customer_id",
    order: Literal["asc","desc"] = "asc",
    db:Session = Depends(get_db)
):

    sort_column = getattr(Customer,sort_by)
    query = select(Customer)

    if order=="asc":
        query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(sort_column.desc())

    customers= db.scalars(
        query.offset(skip).limit(limit)
    ).all()

    return customers

#return specific custoemr
@router.get(
        "/{customer_id}",
        response_model = CustomerResponse
)
def get_customer(
    customer_id:int,
    db:Session = Depends(get_db)
):
    customer = db.get(Customer,customer_id)
    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="customer not found"
        )
    return customer


#post the customer response to database
@router.post(
    "/",
    response_model=CustomerResponse,
    status_code = status.HTTP_201_CREATED
)
def create_customer(
    customer_data:CustomerCreate,
    db:Session = Depends(get_db)
):
    new_customer = Customer(
        customer_name=customer_data.customer_name,
        email = customer_data.email,
        phone=customer_data.phone
    )

    db.add(new_customer)

    try:
        db.commit()
        db.refresh(new_customer)
    except IntegrityError:
        db.rollback()
        raise
    return new_customer


# update a customer
@router.put(
    "/{customer_id}",
    response_model=CustomerResponse
)
def update_customer(
    customer_id:int,
    customer_data:CustomerUpdate,
    db:Session = Depends(get_db)
):
    customer = db.get(Customer,customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="customer not found"
        )

    update_data = customer_data.model_dump(exclude_unset = True)

    if not update_data:
        raise HTTPException(
            status_code= 400,
            detail="at least one field must be provided"
        )
    
    if  "customer_name" in update_data and update_data["customer_name"] is None:
        raise HTTPException(
            status_code=422,
            detail="customer name cannot be null"
        )

    for field ,value in update_data.items():
        setattr(customer,field,value)

    try:
        db.commit()
        db.refresh(customer)

    except IntegrityError:
        db.rollback()
        raise


    return customer


@router.delete(
    "/{customer_id}",
    status_code = status.HTTP_204_NO_CONTENT
)

def delete_customer(
    customer_id:int,
    db:Session  = Depends(get_db)
):
    customer = db.get(Customer,customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="customer not found"
        )

    db.delete(customer)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise

    return None

