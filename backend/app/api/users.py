from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas import user_schemas
from app.database import crud, models

router = APIRouter()

@router.get("/me", response_model=user_schemas.UserProfile)
def read_user_me(
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """Get current user profile details."""
    return current_user

@router.put("/me", response_model=user_schemas.UserProfile)
def update_user_me(
    *,
    db: Session = Depends(deps.get_db),
    update_data: user_schemas.UserUpdate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Update profile.
    Editable: Name, Weight, Height, Rehab Goal, Injured Part, Injury Scale, Diet.
    Backend Logic: Recalculates BMI if height/weight provided.
    """
    user = crud.update_user(db, db_obj=current_user, obj_in=update_data)
    return user