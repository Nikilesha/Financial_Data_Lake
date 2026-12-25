from pydantic import BaseModel, Field, EmailStr, ConfigDict

class UserCreate(BaseModel):
    username: str = Field(min_length=1,max_length=100)
    email: EmailStr
    password:str = Field(min_length=8,max_length=128)
    role_id:int = Field(gt = 0)

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    user_id:int 
    username:str
    email:EmailStr
    role_id:int

    model_config = ConfigDict(from_attribuites = True)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

