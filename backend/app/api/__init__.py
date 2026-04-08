from fastapi import APIRouter
from app.api import auth, users, sessions, ai_assistant, reports, ws_endpoints

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(sessions.router, prefix="/sessions", tags=["Sessions"])
api_router.include_router(ai_assistant.router, prefix="/assistant", tags=["AI Assistant"])
api_router.include_router(reports.router, prefix="/reports", tags=["Reports"])
# Updated to use the new file name
api_router.include_router(ws_endpoints.router, tags=["Live Session"])