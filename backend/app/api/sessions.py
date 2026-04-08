from typing import Any, List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas import session_schemas
from app.database import crud, models

router = APIRouter()

@router.post("/", response_model=session_schemas.SessionResponse)
def create_session_log(
    *,
    db: Session = Depends(deps.get_db),
    session_in: session_schemas.SessionCreate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Called when 'End Session' is clicked.
    Saves: Total Reps, Time, Avg Accuracy, and list of exercises performed.
    """
    session = crud.create_session(db, obj_in=session_in, user_id=current_user.id)
    return session

# FIX: Added | None to allow returning null if no history exists
@router.get("/latest", response_model=session_schemas.SessionResponse | None)
def get_latest_session(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """Get the most recent session for the Home Page KPI."""
    session = crud.get_latest_session(db, user_id=current_user.id)
    if not session:
        return None # Return null instead of {}
    return session

@router.get("/weekly-stats", response_model=session_schemas.WeeklyStats)
def get_dashboard_stats(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Aggregates data for the Dashboard Charts.
    """
    stats = crud.get_weekly_stats(db, user_id=current_user.id)
    return stats