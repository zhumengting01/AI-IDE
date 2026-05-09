from datetime import datetime
from typing import Optional, List
from sqlalchemy import (
    String, Integer, Boolean, Text, DECIMAL, ForeignKey, DateTime, JSON
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.sql import func


class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    display_name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    icon: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    platforms: Mapped[List["Platform"]] = relationship("Platform", back_populates="category")

    def __repr__(self):
        return f"<Category(name={self.name})>"


class Platform(Base):
    __tablename__ = "platforms"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    slug: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    logo_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    website: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    category: Mapped["Category"] = relationship("Category", back_populates="platforms")
    plans: Mapped[List["Plan"]] = relationship("Plan", back_populates="platform")
    models: Mapped[List["Model"]] = relationship("Model", back_populates="platform")
    tool_compatibilities: Mapped[List["ToolCompatibility"]] = relationship(
        "ToolCompatibility", back_populates="platform"
    )
    ai_ide_products: Mapped[List["AIIDEProduct"]] = relationship(
        "AIIDEProduct", back_populates="platform"
    )
    llm_providers: Mapped[List["LLMProvider"]] = relationship(
        "LLMProvider", back_populates="platform"
    )

    def __repr__(self):
        return f"<Platform(name={self.name})>"


class Plan(Base):
    __tablename__ = "plans"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    platform_id: Mapped[int] = mapped_column(ForeignKey("platforms.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    tier: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    price_monthly: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 2), nullable=True)
    price_first_month: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 2), nullable=True)
    price_yearly: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 2), nullable=True)
    prompt_limit: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    weekly_limit: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    monthly_limit: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_recommended: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    platform: Mapped["Platform"] = relationship("Platform", back_populates="plans")
    plan_models: Mapped[List["PlanModel"]] = relationship("PlanModel", back_populates="plan")
    features: Mapped[List["Feature"]] = relationship(
        "Feature",
        primaryjoin="and_(Plan.id==Feature.entity_id, Feature.entity_type=='plan')",
        foreign_keys="Feature.entity_id",
        viewonly=True
    )

    def __repr__(self):
        return f"<Plan(name={self.name})>"


class Model(Base):
    __tablename__ = "models"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    platform_id: Mapped[int] = mapped_column(ForeignKey("platforms.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    is_main: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    platform: Mapped["Platform"] = relationship("Platform", back_populates="models")
    plan_models: Mapped[List["PlanModel"]] = relationship("PlanModel", back_populates="model")

    def __repr__(self):
        return f"<Model(name={self.name})>"


class PlanModel(Base):
    __tablename__ = "plan_models"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    plan_id: Mapped[int] = mapped_column(ForeignKey("plans.id"), nullable=False)
    model_id: Mapped[int] = mapped_column(ForeignKey("models.id"), nullable=False)

    plan: Mapped["Plan"] = relationship("Plan", back_populates="plan_models")
    model: Mapped["Model"] = relationship("Model", back_populates="plan_models")

    def __repr__(self):
        return f"<PlanModel(plan_id={self.plan_id}, model_id={self.model_id})>"


class AIIDEProduct(Base):
    __tablename__ = "ai_ide_products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    platform_id: Mapped[int] = mapped_column(ForeignKey("platforms.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    version: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    pricing_model: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    price_monthly: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 2), nullable=True)
    price_yearly: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 2), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    website: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    download_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    logo_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    screenshot_urls: Mapped[Optional[str]] = mapped_column(JSON, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    platform: Mapped["Platform"] = relationship("Platform", back_populates="ai_ide_products")
    features: Mapped[List["Feature"]] = relationship(
        "Feature",
        primaryjoin="and_(AIIDEProduct.id==Feature.entity_id, Feature.entity_type=='aiide_product')",
        foreign_keys="Feature.entity_id",
        viewonly=True
    )

    def __repr__(self):
        return f"<AIIDEProduct(name={self.name})>"


class LLMProvider(Base):
    __tablename__ = "llm_providers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    platform_id: Mapped[int] = mapped_column(ForeignKey("platforms.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    model_name: Mapped[str] = mapped_column(String(100), nullable=False)
    model_type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    context_length: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    pricing_input: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 4), nullable=True)
    pricing_output: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 4), nullable=True)
    api_endpoint: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    api_docs_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    platform: Mapped["Platform"] = relationship("Platform", back_populates="llm_providers")
    features: Mapped[List["Feature"]] = relationship(
        "Feature",
        primaryjoin="and_(LLMProvider.id==Feature.entity_id, Feature.entity_type=='llm_provider')",
        foreign_keys="Feature.entity_id",
        viewonly=True
    )

    def __repr__(self):
        return f"<LLMProvider(name={self.name}, model={self.model_name})>"


class Feature(Base):
    __tablename__ = "features"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    entity_type: Mapped[str] = mapped_column(String(20), nullable=False)
    entity_id: Mapped[int] = mapped_column(Integer, nullable=False)
    feature_key: Mapped[str] = mapped_column(String(50), nullable=False)
    feature_value: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    def __repr__(self):
        return f"<Feature(key={self.feature_key}, value={self.feature_value})>"


class ToolCompatibility(Base):
    __tablename__ = "tool_compatibilities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    platform_id: Mapped[int] = mapped_column(ForeignKey("platforms.id"), nullable=False)
    tool_name: Mapped[str] = mapped_column(String(100), nullable=False)
    tool_category: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    is_supported: Mapped[bool] = mapped_column(Boolean, default=False)
    note: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    platform: Mapped["Platform"] = relationship("Platform", back_populates="tool_compatibilities")

    def __repr__(self):
        return f"<ToolCompatibility(tool={self.tool_name}, supported={self.is_supported})>"


class DataSource(Base):
    __tablename__ = "data_sources"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    source_type: Mapped[str] = mapped_column(String(20), nullable=False)
    source_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    operator: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="pending")
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )

    category: Mapped["Category"] = relationship("Category")

    def __repr__(self):
        return f"<DataSource(type={self.source_type}, status={self.status})>"
