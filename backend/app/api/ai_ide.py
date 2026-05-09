from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional

from app.database import get_db
from app.models import Category, Platform, AIIDEProduct, Feature
from pydantic import BaseModel

router = APIRouter(prefix="/api/ai-ide", tags=["AI IDE"])


class PlatformResponse(BaseModel):
    id: int
    name: str
    slug: str
    website: Optional[str] = None
    description: Optional[str] = None

    class Config:
        from_attributes = True


class ProductResponse(BaseModel):
    id: int
    name: str
    version: Optional[str] = None
    pricing_model: Optional[str] = None
    price_monthly: Optional[float] = None
    price_yearly: Optional[float] = None
    description: Optional[str] = None
    website: Optional[str] = None
    download_url: Optional[str] = None

    class Config:
        from_attributes = True


class ProductDetailResponse(ProductResponse):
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
        Category.name == "ai_ide",
        Platform.is_active == True
    ).order_by(Platform.sort_order).all()
    return platforms


@router.get("/products", response_model=List[ProductResponse])
def get_products(platform_id: Optional[int] = None, db: Session = Depends(get_db)):
    query = db.query(AIIDEProduct).join(Platform).join(Category).filter(
        Category.name == "ai_ide",
        AIIDEProduct.is_active == True
    )

    if platform_id:
        query = query.filter(AIIDEProduct.platform_id == platform_id)

    products = query.order_by(AIIDEProduct.platform_id).all()
    return products


@router.get("/products/{product_id}", response_model=ProductDetailResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(AIIDEProduct).options(
        joinedload(AIIDEProduct.features)
    ).filter(AIIDEProduct.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="产品不存在")

    features = {f.feature_key: f.feature_value for f in product.features}

    return ProductDetailResponse(
        id=product.id,
        name=product.name,
        version=product.version,
        pricing_model=product.pricing_model,
        price_monthly=product.price_monthly,
        price_yearly=product.price_yearly,
        description=product.description,
        website=product.website,
        download_url=product.download_url,
        features=[
            {"key": k, "value": v} for k, v in features.items()
        ]
    )


@router.get("/comparison")
def get_comparison(db: Session = Depends(get_db)):
    platforms = db.query(Platform).options(
        joinedload(Platform.ai_ide_products)
    ).join(Category).filter(
        Category.name == "ai_ide",
        Platform.is_active == True
    ).order_by(Platform.sort_order).all()

    result = []
    for p in platforms:
        products = [pr for pr in p.ai_ide_products if pr.is_active]
        result.append({
            "id": p.id,
            "name": p.name,
            "slug": p.slug,
            "website": p.website,
            "description": p.description,
            "products": [{
                "id": pr.id,
                "name": pr.name,
                "version": pr.version,
                "pricing_model": pr.pricing_model,
                "price_monthly": pr.price_monthly,
                "price_yearly": pr.price_yearly,
                "description": pr.description,
            } for pr in products]
        })

    return {"platforms": result}
