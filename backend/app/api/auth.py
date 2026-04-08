from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.database import crud, models
from app.schemas import auth_schemas
from app.api import deps
from app.core import security

router = APIRouter()

@router.post("/signup", response_model=auth_schemas.UserResponse)
def create_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: auth_schemas.UserCreate,
) -> Any:
    """
    Sign up new user.
    Fields: Name, age, height, weight, BMI, Rehab Goal, Injury Details, Diet.
    """
    user = crud.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = crud.create_user(db, obj_in=user_in)
    return user

@router.post("/login", response_model=auth_schemas.Token)
def login_access_token(
    db: Session = Depends(deps.get_db), form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests.
    """
    user = crud.authenticate(
        db, email=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    access_token_expires = security.get_expiration_time()
    return {
        "access_token": security.create_access_token(
            user.email, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.post("/forgot-password/verify-email")
def verify_email_exists(
    email_in: auth_schemas.EmailSchema,
    db: Session = Depends(deps.get_db)
) -> Any:
    """Step 1 of Forgot Password: Check if email exists."""
    user = crud.get_user_by_email(db, email=email_in.email)
    if not user:
        raise HTTPException(status_code=404, detail="Email not found")
    return {"msg": "Email verified", "email": user.email}

@router.post("/reset-password")
def reset_password(
    payload: auth_schemas.ResetPasswordRequest,
    db: Session = Depends(deps.get_db)
) -> Any:
    """Step 2 of Forgot Password: Update the password."""
    user = crud.get_user_by_email(db, email=payload.email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    crud.update_password(db, user=user, new_password=payload.new_password)
    return {"msg": "Password updated successfully"}