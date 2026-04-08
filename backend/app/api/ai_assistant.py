from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas import chat_schemas
from app.services.llm_service import LLMService
from app.database import crud, models
import re

router = APIRouter()
llm_service = LLMService()

def _looks_like_adaptive_plan(user_prompt: str, response_text: str) -> bool:
    prompt = (user_prompt or "").lower()
    response = response_text or ""

    prompt_has_plan_intent = any(
        token in prompt for token in ["plan", "rehab schedule", "weekly routine", "adaptive"]
    )
    has_markdown_table = bool(re.search(r"\|.+\|\n\|[\-\s:\|]+\|", response, flags=re.MULTILINE))
    has_day_structure = bool(re.search(r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b", response, flags=re.IGNORECASE))

    return prompt_has_plan_intent or has_markdown_table or has_day_structure

@router.post("/chat", response_model=chat_schemas.ChatResponse)
async def chat_with_assistant(
    *,
    db: Session = Depends(deps.get_db),
    chat_in: chat_schemas.ChatRequest,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    Chat endpoint.
    Context Injected: Diet Type (Vegan/Veg), Injury (ACL/Back), Goal.
    """
    # 1. Fetch user context (Fixed attribute name here)
    context = {
        "diet_type": current_user.diet_type,
        "injury": current_user.medical_condition, # Matches models.py
        "injury_level": current_user.injury_level,
        "goal": current_user.rehab_goal
    }
    
    # 2. Get AI Response
    response_text = await llm_service.get_response(
        message=chat_in.message, 
        context=context
    )

    # Persist likely plan responses automatically so reports always have latest plan.
    if _looks_like_adaptive_plan(chat_in.message, response_text):
        try:
            crud.create_adaptive_plan(
                db,
                obj_in=chat_schemas.AdaptivePlanCreate(
                    plan_content={"raw_markdown": response_text}
                ),
                user_id=current_user.id,
            )
        except Exception as e:
            # Do not fail chat if plan persistence fails.
            print(f"Adaptive plan auto-save failed: {e}")
    
    return {"response": response_text}

@router.post("/save-plan")
def save_adaptive_plan(
    *,
    db: Session = Depends(deps.get_db),
    plan_in: chat_schemas.AdaptivePlanCreate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    When the user asks to generate a plan, the frontend can save it
    so it appears in the PDF report later.
    """
    crud.create_adaptive_plan(db, obj_in=plan_in, user_id=current_user.id)
    return {"msg": "Plan saved successfully"}