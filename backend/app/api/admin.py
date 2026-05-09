from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.models import Category, DataSource
from pydantic import BaseModel
from app.crawler import CRAWLER_REGISTRY, run_crawler

router = APIRouter(prefix="/api/admin", tags=["Admin"])


class CrawlerTriggerRequest(BaseModel):
    category: str
    platform: Optional[str] = None


class CrawlerStatusResponse(BaseModel):
    status: str
    message: str


class DataSourceResponse(BaseModel):
    id: int
    source_type: str
    source_url: Optional[str]
    status: str
    operator: Optional[str]
    created_at: str

    class Config:
        from_attributes = True


@router.post("/crawler/trigger")
async def trigger_crawler(
    request: CrawlerTriggerRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    category = request.category
    platform = request.platform

    if category not in CRAWLER_REGISTRY:
        raise HTTPException(status_code=400, detail=f"未知分类: {category}")

    if platform:
        if platform not in CRAWLER_REGISTRY[category]:
            raise HTTPException(status_code=400, detail=f"未知平台: {platform}")
        platforms_to_crawl = [platform]
    else:
        platforms_to_crawl = list(CRAWLER_REGISTRY[category].keys())

    for p in platforms_to_crawl:
        data_source = DataSource(
            source_type="crawler",
            category_id=db.query(Category).filter(Category.name == category).first().id,
            status="running"
        )
        db.add(data_source)
        db.commit()

        background_tasks.add_task(run_crawler_task, category, p, data_source.id)

    return {
        "status": "started",
        "message": f"开始爬取 {len(platforms_to_crawl)} 个平台",
        "platforms": platforms_to_crawl
    }


def run_crawler_task(category: str, platform: str, data_source_id: int):
    from app.database import SessionLocal

    db = SessionLocal()
    try:
        result = run_crawler(category, platform)

        data_source = db.query(DataSource).filter(DataSource.id == data_source_id).first()
        if data_source:
            data_source.status = "success" if result.success else "failed"
            data_source.error_message = result.error
            db.commit()

    except Exception as e:
        data_source = db.query(DataSource).filter(DataSource.id == data_source_id).first()
        if data_source:
            data_source.status = "failed"
            data_source.error_message = str(e)
            db.commit()
    finally:
        db.close()


@router.get("/crawler/status")
def get_crawler_status(db: Session = Depends(get_db)):
    recent = db.query(DataSource).order_by(DataSource.created_at.desc()).limit(10).all()

    return {
        "recent": [{
            "id": ds.id,
            "source_type": ds.source_type,
            "status": ds.status,
            "created_at": ds.created_at.isoformat() if ds.created_at else None
        } for ds in recent]
    }


@router.get("/crawler/history", response_model=list[DataSourceResponse])
def get_crawler_history(
    limit: int = 50,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(DataSource).order_by(DataSource.created_at.desc())

    if status:
        query = query.filter(DataSource.status == status)

    sources = query.limit(limit).all()

    return [{
        "id": ds.id,
        "source_type": ds.source_type,
        "source_url": ds.source_url,
        "status": ds.status,
        "operator": ds.operator,
        "created_at": ds.created_at.isoformat() if ds.created_at else None
    } for ds in sources]
