from pydantic import BaseModel , Field, EmailStr, ConfigDict

class CustomerCreate(BaseModel):

    customer_name: str = Field(
        min_length = 1,
        max_length = 150
    )

    email: EmailStr| None = None

    phone: str| None = Field(
        default = None,
        max_length = 20
    )

class CustomerUpdate(BaseModel):
    customer_name : str | None  = Field(
        default = None,
        min_length = 1,
        max_length = 150
    )

    email: EmailStr | None = None

    phone: str| None = Field(
        default = None,
        max_length = 20
    )

class CustomerResponse(BaseModel):
    customer_id:int
    customer_name:str
    email: EmailStr|None
    phone: str|None

    model_config = ConfigDict(from_attributes=True)

    