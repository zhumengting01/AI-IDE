from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import os

from app.api import api_router
from app.config import settings

app = FastAPI(
    title="AI 对比分析平台",
    description="全面对比 Coding Plan、AI IDE、AI 大模型",
    version="1.0.0"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "frontend"))
TEMPLATES_DIR = os.path.join(FRONTEND_DIR, "templates")

if os.path.exists(TEMPLATES_DIR):
    templates = Jinja2Templates(directory=TEMPLATES_DIR)

    @app.get("/", response_class=HTMLResponse)
    async def root(request: Request):
        return templates.TemplateResponse("index.html", {"request": request})

    @app.get("/index.html", response_class=HTMLResponse)
    async def index(request: Request):
        return templates.TemplateResponse("index.html", {"request": request})

    @app.get("/coding-plan", response_class=HTMLResponse)
    async def coding_plan(request: Request):
        return templates.TemplateResponse("coding_plan.html", {"request": request})

    @app.get("/coding-plan.html", response_class=HTMLResponse)
    async def coding_plan_html(request: Request):
        return templates.TemplateResponse("coding_plan.html", {"request": request})

    @app.get("/ai-ide", response_class=HTMLResponse)
    async def ai_ide(request: Request):
        return templates.TemplateResponse("ai_ide.html", {"request": request})

    @app.get("/ai-ide.html", response_class=HTMLResponse)
    async def ai_ide_html(request: Request):
        return templates.TemplateResponse("ai_ide.html", {"request": request})

    @app.get("/llm", response_class=HTMLResponse)
    async def llm(request: Request):
        return templates.TemplateResponse("llm.html", {"request": request})

    @app.get("/llm.html", response_class=HTMLResponse)
    async def llm_html(request: Request):
        return templates.TemplateResponse("llm.html", {"request": request})

    @app.get("/admin", response_class=HTMLResponse)
    async def admin(request: Request):
        return templates.TemplateResponse("admin.html", {"request": request})

    @app.get("/admin.html", response_class=HTMLResponse)
    async def admin_html(request: Request):
        return templates.TemplateResponse("admin.html", {"request": request})

    static_dir = os.path.join(FRONTEND_DIR, "static")
    if os.path.exists(static_dir):
        app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.include_router(api_router)


@app.get("/api/health")
async def health_check():
    return {"status": "ok", "app": settings.APP_NAME}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
