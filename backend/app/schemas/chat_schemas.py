from pydantic import BaseModel
from typing import Dict, Any, Optional

# User sends a message
class ChatRequest(BaseModel):
    message: str

# AI responds
class ChatResponse(BaseModel):
    response: str

# Save Adaptive Plan (For Report Generation)
class AdaptivePlanCreate(BaseModel):
    # This can be a structured JSON (Table data) or HTML string
    # Example: {"Monday": "Rest", "Tuesday": "Leg Raises 3x10"}
    plan_content: Any