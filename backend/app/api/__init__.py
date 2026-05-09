from fastapi import APIRouter

from app.api import coding_plan, ai_ide, llm, admin

api_router = APIRouter()

api_router.include_router(coding_plan.router)
api_router.include_router(ai_ide.router)
api_router.include_router(llm.router)
api_router.include_router(admin.router)
