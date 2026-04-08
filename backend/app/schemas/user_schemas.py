from typing import Optional
from pydantic import BaseModel

# Profile Response (What the frontend receives on /users/me)
class UserProfile(BaseModel):
    id: int
    email: str
    full_name: str
    
    # Optional to handle potential NULLs in DB
    age: Optional[int] = None
    gender: Optional[str] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    bmi: Optional[float] = None
    rehab_goal: Optional[str] = None
    medical_condition: Optional[str] = None
    injury_level: Optional[int] = None
    diet_type: Optional[str] = None

    class Config:
        from_attributes = True

# Update Request (What the frontend sends on Edit Profile)
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None       # <--- ADDED
    height: Optional[float] = None
    weight: Optional[float] = None
    bmi: Optional[float] = None        # <--- ADDED
    rehab_goal: Optional[str] = None
    medical_condition: Optional[str] = None
    injury_level: Optional[int] = None
    diet_type: Optional[str] = None