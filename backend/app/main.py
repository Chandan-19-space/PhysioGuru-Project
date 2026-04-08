# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.core.config import settings
# from app.api import api_router
# from app.database.session import engine
# from app.database.base import Base  # Imports models so they are registered

# # 1. Create Database Tables
# # In a production environment, you would use Alembic for migrations.
# # For this setup, this command automatically creates the tables (Users, Sessions, etc.)
# # in Postgres when the server starts.
# Base.metadata.create_all(bind=engine)

# # 2. Initialize FastAPI App
# app = FastAPI(
#     title=settings.PROJECT_NAME,
#     openapi_url=f"{settings.API_V1_STR}/openapi.json",
#     description="Backend API for PhysioGuru: AI-Powered Virtual Rehab Assistant"
# )

# # 3. Configure CORS (Cross-Origin Resource Sharing)
# # This is CRITICAL. It allows your React frontend (running on localhost:5173)
# # to send requests to this backend (running on localhost:8000).
# if settings.BACKEND_CORS_ORIGINS:
#     # Allow all origins for development to prevent 400/403 errors
#     app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # Allows all origins
#     allow_credentials=True,
#     allow_methods=["*"],  # Allows all methods
#     allow_headers=["*"],  # Allows all headers
# )

# # 4. Include the API Router
# # This registers all the routes we created in app/api/ (Auth, Users, Sessions, Chat, Reports, WebSocket)
# app.include_router(api_router, prefix=settings.API_V1_STR)

# # 5. Root / Health Check Endpoint
# @app.get("/")
# def read_root():
#     return {
#         "message": f"Welcome to {settings.PROJECT_NAME} API",
#         "docs_url": "/docs",
#         "status": "running"
#     }
# from fastapi.middleware.cors import CORSMiddleware

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # or ["http://localhost:5173"]
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api import api_router
from app.database.session import engine
from app.database.base import Base

# ✅ Create DB tables
Base.metadata.create_all(bind=engine)

# ✅ Create app
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    description="Backend API for PhysioGuru: AI-Powered Virtual Rehab Assistant"
)

# ✅ CORS (ONLY ONCE)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include routes
app.include_router(api_router, prefix=settings.API_V1_STR)

# ✅ Root endpoint
@app.get("/")
def read_root():
    return {
        "message": f"Welcome to {settings.PROJECT_NAME} API",
        "docs_url": "/docs",
        "status": "running"
    }