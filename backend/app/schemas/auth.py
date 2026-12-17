from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=2, max_length=150)
    organization_name: str = Field(min_length=2, max_length=150)


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: str
    organization_id: int

    model_config = {"from_attributes": True}
class LoginRequest(BaseModel):
    email: EmailStr
    password: str    

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"    