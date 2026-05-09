from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional

from app.database import get_db
from app.models import Category, Platform, LLMProvider, Feature
from pydantic import BaseModel

router = APIRouter(prefix="/api/llm", tags=["LLM"])


class PlatformResponse(BaseModel):
    id: int
    name: str
    slug: str
    website: Optional[str] = None
    description: Optional[str] = None

    class Config:
        from_attributes = True


class LLMProviderResponse(BaseModel):
    id: int
    name: str
    model_name: str
    model_type: Optional[str] = None
    context_length: Optional[int] = None
    pricing_input: Optional[float] = None
    pricing_output: Optional[float] = None
    api_endpoint: Optional[str] = None
    api_docs_url: Optional[str] = None

    class Config:
        from_attributes = True


class LLMProviderDetailResponse(LLMProviderResponse):
    features: List[dict] = []

    class Config:
        from_attributes = True


class ComparisonResponse(BaseModel):
    platforms: List[dict]

    class Config:
        from_attributes = True


@router.get("/platforms", response_model=List[PlatformResponse])
def get_platforms(db: Session = Depends(get_db)):
    platforms = db.query(Platform).join(Category).filter(
        Category.name == "llm",
        Platform.is_active == True
    ).order_by(Platform.sort_order).all()
    return platforms


@router.get("/providers", response_model=List[LLMProviderResponse])
def get_providers(platform_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(LLMProvider).join(Platform).join(Category).filter(
        Category.name == "llm",
        LLMProvider.is_active == True
    )

    if platform_id:
        query = query.filter(LLMProvider.platform_id == platform_id)

    providers = query.order_by(LLMProvider.platform_id).all()
    return providers


@router.get("/providers/{provider_id}", response_model=LLMProviderDetailResponse)
def get_provider(provider_id: int, db: Session = Depends(get_db)):
    provider = db.query(LLMProvider).options(
        joinedload(LLMProvider.features)
    ).filter(LLMProvider.id == provider_id).first()

    if not provider:
        raise HTTPException(status_code=404, detail="提供商不存在")

    features = {f.feature_key: f.feature_value for f in provider.features}

    return LLMProviderDetailResponse(
        id=provider.id,
        name=provider.name,
        model_name=provider.model_name,
        model_type=provider.model_type,
        context_length=provider.context_length,
        pricing_input=provider.pricing_input,
        pricing_output=provider.pricing_output,
        api_endpoint=provider.api_endpoint,
        api_docs_url=provider.api_docs_url,
        features=[{"key": k, "value": v} for k, v in features.items()]
    )


@router.get("/comparison")
def get_comparison(db: Session = Depends(get_db)):
    platforms = db.query(Platform).options(
        joinedload(Platform.llm_providers)
    ).join(Category).filter(
        Category.name == "llm",
        Platform.is_active == True
    ).order_by(Platform.sort_order).all()

    result = []
    for p in platforms:
        providers = [pr for pr in p.llm_providers if pr.is_active]
        result.append({
            "id": p.id,
            "name": p.name,
            "slug": p.slug,
            "website": p.website,
            "description": p.description,
            "providers": [{
                "id": pr.id,
                "name": pr.name,
                "model_name": pr.model_name,
                "model_type": pr.model_type,
                "context_length": pr.context_length,
                "pricing_input": pr.pricing_input,
                "pricing_output": pr.pricing_output,
            } for pr in providers]
        })

    return {"platforms": result}
