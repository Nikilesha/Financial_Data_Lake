from fastapi import APIRouter, Depends, status, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

from app.db.session import get_db
from app.db.orm_models import Vendor
from app.schemas.vendors import VendorCreate, VendorResponse, VendorUpdate

from typing import Literal

router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


@router.post(
    "/",
    response_model=VendorResponse,
    status_code=status.HTTP_201_CREATED
)


#create a new vendor
def create_vendor(
    vendor_data:VendorCreate,
    db:Session= Depends(get_db)
):
    new_vendor = Vendor(
        vendor_name=vendor_data.vendor_name,
        email=vendor_data.email,
        phone=vendor_data.phone
    )

    db.add(new_vendor)

    try:
        db.commit()
        db.refresh(new_vendor)
    except IntegrityError:
        db.rollback()
        raise


    return new_vendor

#return all vendors
@router.get(
    "/",
    response_model=list[VendorResponse]
)

def get_vendors(
    skip:int = Query(default=0,ge=0),
    limit:int = Query(default=10,ge=1,le=100),
    sort_by: Literal["vendor_id","vendor_name"] = "vendor_id",
    order: Literal["asc","desc"] = "asc",
    db:Session= Depends(get_db)
):
    sort_column = getattr(Vendor,sort_by)
    query = select(Vendor)

    if order == "asc":
        query = query.order_by(sort_column.asc())
    else:
        query = query.order_by(sort_column.desc())

    vendors = db.scalars(
        query.offset(skip).limit(limit)
    ).all()

    return vendors

#return specific vendor
@router.get(
    "/{vendor_id}",
    response_model=VendorResponse
)

def get_vendor(
    vendor_id:int,
    db:Session= Depends(get_db)
):
    vendor = db.get(Vendor,vendor_id)

    if vendor is None:
        raise HTTPException(
            status_code= 404,
            detail="Vendor not found"
        )

    return vendor

#update a vendor
@router.put(
    "/{vendor_id}",
    response_model=VendorResponse
)

def update_vendor(
    vendor_id:int,
    vendor_data:VendorUpdate,
    db:Session = Depends(get_db)
):
    vendor = db.get(Vendor,vendor_id)

    if vendor is None:
        raise HTTPException(
            status_code=  404,
            detail="Vendor not found"
        )

    update_data =  vendor_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="At least one field must be provided"
        )

    if "vendor_name" in update_data and update_data["vendor_name"] is None:
        raise HTTPException(
            status_code=422,
            detail="Vendor name cannot be null"
        )

    if "email" in update_data and update_data["email"] is None:
        raise HTTPException(
            status_code=422,
            detail="Vendor email cannot be null"
        )

    for field,value in update_data.items():
        setattr(vendor,field,value)

    try:
        db.commit()
        db.refresh(vendor)
    except IntegrityError:
        db.rollback()
        raise

    return vendor


#delete a vendor
@router.delete(
    "/{vendor_id}",
    status_code= status.HTTP_204_NO_CONTENT
)

def delete_vendor(
    vendor_id: int,
    db:Session = Depends(get_db)
):
    vendor = db.get(Vendor,vendor_id)

    if vendor is None:
        raise HTTPException(
            status_code=404,
            detail="vendor not found"
        )

    db.delete(vendor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise

    return None