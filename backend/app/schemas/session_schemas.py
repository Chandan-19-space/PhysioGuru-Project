from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from datetime import datetime

# Helper for Exercise Log Details
class ExerciseLogItem(BaseModel):
    exercise: str
    reps: int
    sets: int
    avg_accuracy: float

# Received from Frontend when "End Session" is clicked
class SessionCreate(BaseModel):
    duration_seconds: int
    total_reps: int
    avg_accuracy: float
    calories_burned: Optional[int] = 0
    
    # Detailed logs: [{"exercise": "Squats", "reps": 10...}]
    exercise_log: List[Dict[str, Any]] = [] 
    
    # For Pie Chart: {"Legs": 40, "Arms": 30}
    muscle_focus: Dict[str, int] = {} 

# Sent to Frontend for Session History
class SessionResponse(SessionCreate):
    id: int
    user_id: int
    date: datetime

    class Config:
        from_attributes = True

# Dashboard Graph Data Structures
class DailyTrend(BaseModel):
    day: str       # "Monday", "Tuesday"
    accuracy: int  # 0-100

class WeeklyStats(BaseModel):
    accuracy_trend: List[DailyTrend]
    muscle_focus: Dict[str, int]
    total_reps: int
    total_calories: int
    total_duration: int
    active_days: int