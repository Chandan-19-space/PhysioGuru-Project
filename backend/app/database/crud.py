from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import models
from app.schemas import auth_schemas, session_schemas, user_schemas, chat_schemas
from app.core.security import get_password_hash, verify_password
from datetime import datetime, timedelta

# ---------------------------------------------------------------------
# USER CRUD
# ---------------------------------------------------------------------
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, obj_in: auth_schemas.UserCreate):
    hashed_password = get_password_hash(obj_in.password)
    db_obj = models.User(
        email=obj_in.email,
        hashed_password=hashed_password,
        full_name=obj_in.full_name,
        age=obj_in.age,
        gender=obj_in.gender,
        height=obj_in.height,
        weight=obj_in.weight,
        bmi=obj_in.bmi,
        rehab_goal=obj_in.rehab_goal,
        medical_condition=obj_in.medical_condition,
        injury_level=obj_in.injury_level,
        diet_type=obj_in.diet_type
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def authenticate(db: Session, email: str, password: str):
    user = get_user_by_email(db, email=email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

def update_user(db: Session, db_obj: models.User, obj_in: user_schemas.UserUpdate):
    # Convert Pydantic model to dict, excluding unset fields
    update_data = obj_in.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_password(db: Session, user: models.User, new_password: str):
    user.hashed_password = get_password_hash(new_password)
    db.add(user)
    db.commit()

# ---------------------------------------------------------------------
# SESSION CRUD
# ---------------------------------------------------------------------
def create_session(db: Session, obj_in: session_schemas.SessionCreate, user_id: int):
    # 1. Calculate approximate calories if not provided (simple heuristic)
    # Approx 0.1 kcal per rep (very rough estimate for rehab)
    calories = obj_in.calories_burned
    if not calories:
        calories = int(obj_in.total_reps * 0.5)

    db_obj = models.WorkoutSession(
        user_id=user_id,
        duration_seconds=obj_in.duration_seconds,
        total_reps=obj_in.total_reps,
        avg_accuracy=obj_in.avg_accuracy,
        calories_burned=calories,
        exercise_log=obj_in.exercise_log,
        muscle_focus=obj_in.muscle_focus
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_latest_session(db: Session, user_id: int):
    return db.query(models.WorkoutSession)\
             .filter(models.WorkoutSession.user_id == user_id)\
             .order_by(models.WorkoutSession.date.desc())\
             .first()

def get_weekly_stats(db: Session, user_id: int):
    """
    Generates data for Dashboard Charts.
    Returns last 7 days of activity.
    """
    today = datetime.utcnow().date()
    start_date = today - timedelta(days=6) # Last 7 days including today

    # Fetch sessions
    sessions = db.query(models.WorkoutSession)\
                 .filter(models.WorkoutSession.user_id == user_id)\
                 .filter(models.WorkoutSession.date >= start_date)\
                 .all()

    # Data Containers
    daily_accuracy = { (start_date + timedelta(days=i)).strftime("%A"): 0 for i in range(7) }
    daily_count = { (start_date + timedelta(days=i)).strftime("%A"): 0 for i in range(7) }
    
    total_reps = 0
    total_calories = 0
    total_duration = 0
    muscle_focus_agg = {"Legs": 0, "Arms": 0, "Core": 0, "Back": 0}

    # Aggregate Data
    for s in sessions:
        day_name = s.date.strftime("%A") # e.g., "Monday"
        
        # Accuracy Avg logic
        if day_name in daily_accuracy:
            daily_accuracy[day_name] += s.avg_accuracy
            daily_count[day_name] += 1
            
        total_reps += s.total_reps
        total_calories += s.calories_burned
        total_duration += s.duration_seconds
        
        # Muscle Focus
        if s.muscle_focus:
            for muscle, val in s.muscle_focus.items():
                if muscle in muscle_focus_agg:
                    muscle_focus_agg[muscle] += val

    # Final Formatting for Recharts
    accuracy_trend = []
    for day, acc_sum in daily_accuracy.items():
        count = daily_count[day]
        avg = int(acc_sum / count) if count > 0 else 0
        accuracy_trend.append({"day": day, "accuracy": avg})

    return {
        "accuracy_trend": accuracy_trend,
        "muscle_focus": muscle_focus_agg,
        "total_reps": total_reps,
        "total_calories": total_calories,
        "total_duration": total_duration,
        "active_days": sum(1 for c in daily_count.values() if c > 0)
    }

# ---------------------------------------------------------------------
# ADAPTIVE PLAN CRUD
# ---------------------------------------------------------------------
def create_adaptive_plan(db: Session, obj_in: chat_schemas.AdaptivePlanCreate, user_id: int):
    db_obj = models.AdaptivePlan(
        user_id=user_id,
        plan_content=obj_in.plan_content
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_latest_adaptive_plan(db: Session, user_id: int):
    return db.query(models.AdaptivePlan)\
             .filter(models.AdaptivePlan.user_id == user_id)\
             .order_by(models.AdaptivePlan.created_at.desc(), models.AdaptivePlan.id.desc())\
             .first()