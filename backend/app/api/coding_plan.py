from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional

from app.database import get_db
from app.models import Category, Platform, Plan, Model, Feature, ToolCompatibility
from pydantic import BaseModel

router = APIRouter(prefix="/api/coding-plan", tags=["Coding Plan"])


class PlatformResponse(BaseModel):
    id: int
    name: str
    slug: str
    logo_url: Optional[str] = None
    website: Optional[str] = None
    description: Optional[str] = None

    class Config:
        from_attributes = True


class PlanResponse(BaseModel):
    id: int
    name: str
    tier: Optional[str] = None
    price_monthly: Optional[float] = None
    price_first_month: Optional[float] = None
    price_yearly: Optional[float] = None
    prompt_limit: Optional[str] = None
    weekly_limit: Optional[str] = None
    monthly_limit: Optional[str] = None
    description: Optional[str] = None
    is_recommended: bool = False

    class Config:
        from_attributes = True


class PlatformDetailResponse(PlatformResponse):
    plans: List[PlanResponse] = []
    tool_count: int = 0

    class Config:
        from_attributes = True


class ToolCompatibilityResponse(BaseModel):
    id: int
    tool_name: str
    tool_category: Optional[str] = None
    is_supported: bool

    class Config:
        from_attributes = True


class ComparisonResponse(BaseModel):
    platforms: List[PlatformDetailResponse]
    tools: List[dict]


@router.get("/platforms", response_model=List[PlatformResponse])
def get_platforms(db: Session = Depends(get_db)):
    platforms = db.query(Platform).join(Category).filter(
        Category.name == "coding_plan",
        Platform.is_active == True
    ).order_by(Platform.sort_order).all()
    return platforms


@router.get("/platforms/{platform_id}", response_model=PlatformDetailResponse)
def get_platform(platform_id: int, db: Session = Depends(get_db)):
    platform = db.query(Platform).options(
        joinedload(Platform.plans),
        joinedload(Platform.tool_compatibilities)
    ).filter(Platform.id == platform_id).first()

    if not platform:
        raise HTTPException(status_code=404, detail="平台不存在")

    plans = [p for p in platform.plans if p.is_active]
    tool_count = len([t for t in platform.tool_compatibilities if t.is_supported])

    return PlatformDetailResponse(
        id=platform.id,
        name=platform.name,
        slug=platform.slug,
        logo_url=platform.logo_url,
        website=platform.website,
        description=platform.description,
        plans=plans,
        tool_count=tool_count
    )


@router.get("/plans", response_model=List[PlanResponse])
def get_plans(
    platform_id: Optional[int] = None,
    tier: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Plan).join(Platform).join(Category).filter(
        Category.name == "coding_plan",
        Plan.is_active == True,
        Platform.is_active == True
    )

    if platform_id:
        query = query.filter(Plan.platform_id == platform_id)
    if tier:
        query = query.filter(Plan.tier == tier)

    plans = query.order_by(Plan.platform_id, Plan.tier).all()
    return plans


@router.get("/plans/{plan_id}", response_model=PlanResponse)
def get_plan(plan_id: int, db: Session = Depends(get_db)):
    plan = db.query(Plan).filter(Plan.id == plan_id).first()
    if not plan:
        raise HTTPException(status_code=404, detail="套餐不存在")
    return plan


@router.get("/tools", response_model=List[ToolCompatibilityResponse])
def get_tools(platform_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(ToolCompatibility).join(Platform).join(Category).filter(
        Category.name == "coding_plan"
    )

    if platform_id:
        query = query.filter(ToolCompatibility.platform_id == platform_id)

    tools = query.all()
    return tools


@router.get("/comparison")
def get_comparison(db: Session = Depends(get_db)):
    platforms = db.query(Platform).options(
        joinedload(Platform.plans),
        joinedload(Platform.tool_compatibilities)
    ).join(Category).filter(
        Category.name == "coding_plan",
        Platform.is_active == True
    ).order_by(Platform.sort_order).all()

    result = []
    for p in platforms:
        active_plans = [pl for pl in p.plans if pl.is_active]
        tools = [t for t in p.tool_compatibilities if t.is_supported]

        result.append({
            "id": p.id,
            "name": p.name,
            "slug": p.slug,
            "website": p.website,
            "description": p.description,
            "plans": [{
                "id": pl.id,
                "name": pl.name,
                "tier": pl.tier,
                "price_monthly": pl.price_monthly,
                "price_first_month": pl.price_first_month,
                "prompt_limit": pl.prompt_limit,
                "description": pl.description,
                "is_recommended": pl.is_recommended
            } for pl in active_plans],
            "tool_count": len(tools),
            "tools": [{"name": t.tool_name, "category": t.tool_category} for t in tools]
        })

    all_tools = db.query(ToolCompatibility).join(Platform).join(Category).filter(
        Category.name == "coding_plan",
        ToolCompatibility.is_supported == True
    ).all()

    tool_names = list(set([t.tool_name for t in all_tools]))

    return {
        "platforms": result,
        "tool_matrix": tool_names
    }
