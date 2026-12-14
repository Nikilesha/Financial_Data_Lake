from pydantic import BaseModel , Field, EmailStr, ConfigDict

class VendorCreate(BaseModel):
    vendor_name:str = Field(
        min_length=1,
        max_length = 150
    )

    email: EmailStr

    phone:str = Field(
        default =None,
        max_length = 20
    )

class VendorUpdate(BaseModel):
    vendor_name:str|None = Field(
        default=None,
        min_length = 1,
        max_length = 150
    )

    email:str | None = None

    phone:str | None = Field(
        default=None,
        min_length = 1,
        max_length=20
    )

class VendorResponse(BaseModel):
    vendor_id:int
    vendor_nmae:str
    email:EmailStr
    phone:str|None

    model_config = ConfigDict(from_attributrs=True)

