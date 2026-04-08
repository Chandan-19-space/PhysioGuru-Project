from typing import Optional
from pydantic import BaseModel, EmailStr, Field

# Shared properties
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    age: Optional[int] = None
    gender: Optional[str] = None
    height: Optional[float] = None  # cm
    weight: Optional[float] = None  # kg
    bmi: Optional[float] = None
    
    # Rehab Specifics
    rehab_goal: Optional[str] = None       # e.g., "Knee Injury Recovery"
    medical_condition: Optional[str] = None # e.g., "ACL Tear"
    injury_level: Optional[int] = Field(None, ge=1, le=10) # Scale 1-10
    diet_type: Optional[str] = None        # Veg, Non-Veg, Vegan, etc.

# Properties to receive via API on creation (Sign Up)
class UserCreate(UserBase):
    password: str

# Response after Sign Up / Profile Fetch
class UserResponse(UserBase):
    id: int
    
    class Config:
        from_attributes = True

# Login Token
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None

# Forgot Password Flow
class EmailSchema(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    email: EmailStr
    new_password: str