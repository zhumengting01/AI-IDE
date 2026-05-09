from datetime import datetime
from app.models import (
    Category, Platform, Plan, Model, PlanModel, Feature,
    ToolCompatibility, AIIDEProduct, LLMProvider
)
from app.database import SessionLocal, engine
from app.models import Base


def init_database():
    Base.metadata.create_all(bind=engine)


def seed_data():
    db = SessionLocal()
    try:
        if db.query(Category).count() > 0:
            print("数据已存在，跳过初始化")
            return

        categories = [
            Category(
                name="coding_plan",
                display_name="Coding Plan",
                description="AI 编程订阅套餐对比",
                icon="/static/icons/coding-plan.svg",
                sort_order=1
            ),
            Category(
                name="ai_ide",
                display_name="AI IDE",
                description="AI 增强集成开发环境对比",
                icon="/static/icons/ai-ide.svg",
                sort_order=2
            ),
            Category(
                name="llm",
                display_name="AI 大模型",
                description="大语言模型服务对比",
                icon="/static/icons/llm.svg",
                sort_order=3
            ),
        ]
        db.add_all(categories)
        db.flush()

        platforms_coding_plan = [
            Platform(
                category_id=categories[0].id,
                name="智谱 GLM",
                slug="zhipu-glm",
                website="https://glm.cn",
                description="智谱 AI 编程平台，提供 GLM-5 等主力模型",
                sort_order=1
            ),
            Platform(
                category_id=categories[0].id,
                name="MiniMax",
                slug="minimax",
                website="https://www.minimax.com",
                description="MiniMax AI 编程平台，提供 M2.7 模型",
                sort_order=2
            ),
            Platform(
                category_id=categories[0].id,
                name="Kimi",
                slug="kimi",
                website="https://www.moonshot.cn",
                description="月之暗面 Kimi 编程平台",
                sort_order=3
            ),
            Platform(
                category_id=categories[0].id,
                name="火山引擎方舟",
                slug="volcano-ark",
                website="https://www.volcengine.com",
                description="字节跳动火山引擎编程平台",
                sort_order=4
            ),
            Platform(
                category_id=categories[0].id,
                name="阿里云百炼",
                slug="ali-bailian",
                website="https://www.bailian.cn",
                description="阿里云百炼编程平台",
                sort_order=5
            ),
            Platform(
                category_id=categories[0].id,
                name="腾讯云",
                slug="tencent-cloud",
                website="https://cloud.tencent.com",
                description="腾讯云 AI 编程平台",
                sort_order=6
            ),
        ]
        db.add_all(platforms_coding_plan)
        db.flush()

        plans_data = [
            {
                "platform": "zhipu-glm",
                "plans": [
                    {
                        "name": "Lite",
                        "tier": "lite",
                        "price_monthly": 49,
                        "prompt_limit": "~80 prompts/5h",
                        "description": "轻量级工作负载，面向轻度开发场景",
                        "is_recommended": False
                    },
                    {
                        "name": "Pro",
                        "tier": "pro",
                        "price_monthly": 149,
                        "prompt_limit": "~400 prompts/5h",
                        "description": "最受欢欢迎，MCP 工具支持",
                        "is_recommended": True
                    },
                    {
                        "name": "Max",
                        "tier": "max",
                        "price_monthly": 469,
                        "prompt_limit": "~1600 prompts/5h",
                        "description": "量大管饱，新模型首发",
                        "is_recommended": False
                    },
                ]
            },
            {
                "platform": "minimax",
                "plans": [
                    {
                        "name": "Starter",
                        "tier": "starter",
                        "price_monthly": 29,
                        "prompt_limit": "40 prompts/5h",
                        "description": "入门级开发场景",
                        "is_recommended": False
                    },
                    {
                        "name": "Plus",
                        "tier": "plus",
                        "price_monthly": 49,
                        "prompt_limit": "100 prompts/5h",
                        "description": "2.5倍 Starter 用量",
                        "is_recommended": True
                    },
                    {
                        "name": "Max",
                        "tier": "max",
                        "price_monthly": 119,
                        "prompt_limit": "300 prompts/5h",
                        "description": "7.5倍 Starter 用量",
                        "is_recommended": False
                    },
                ]
            },
            {
                "platform": "kimi",
                "plans": [
                    {
                        "name": "基础版",
                        "tier": "lite",
                        "price_monthly": 49,
                        "prompt_limit": "300-1200次/5h",
                        "description": "Kimi K2.5 模型",
                        "is_recommended": True
                    },
                ]
            },
            {
                "platform": "volcano-ark",
                "plans": [
                    {
                        "name": "标准版",
                        "tier": "plus",
                        "price_monthly": 40,
                        "prompt_limit": "数倍 Claude Pro 用量",
                        "description": "6个模型自由切换，Auto智能选模型",
                        "is_recommended": True
                    },
                ]
            },
            {
                "platform": "ali-bailian",
                "plans": [
                    {
                        "name": "Lite",
                        "tier": "lite",
                        "price_monthly": 40,
                        "price_first_month": 7.9,
                        "prompt_limit": "1200次/5h",
                        "description": "千问全家桶，支持 GLM-4.7/Kimi K2.5",
                        "is_recommended": False
                    },
                    {
                        "name": "Pro",
                        "tier": "pro",
                        "price_monthly": 200,
                        "prompt_limit": "6000次/5h",
                        "description": "大用量",
                        "is_recommended": True
                    },
                ]
            },
            {
                "platform": "tencent-cloud",
                "plans": [
                    {
                        "name": "Lite",
                        "tier": "lite",
                        "price_monthly": 40,
                        "price_first_month": 7.9,
                        "prompt_limit": "1200次/5h",
                        "description": "腾讯自研 HY 2.0 模型",
                        "is_recommended": True
                    },
                ]
            },
        ]

        platform_map = {p.slug: p for p in platforms_coding_plan}
        all_plans = []

        for pd in plans_data:
            platform = platform_map[pd["platform"]]
            for plan_data in pd["plans"]:
                plan = Plan(platform_id=platform.id, **plan_data)
                db.add(plan)
                all_plans.append(plan)
        db.flush()

        models_data = [
            {"platform": "zhipu-glm", "name": "GLM-5", "description": "最新主力模型", "is_main": True},
            {"platform": "zhipu-glm", "name": "GLM-4.7", "description": "上一代主力模型", "is_main": False},
            {"platform": "minimax", "name": "M2.7", "description": "正常版约50TPS", "is_main": True},
            {"platform": "minimax", "name": "M2.7-highspeed", "description": "极速版约100TPS", "is_main": False},
            {"platform": "kimi", "name": "Kimi K2.5", "description": "月之暗面最新模型", "is_main": True},
            {"platform": "volcano-ark", "name": "Doubao-Seed-2.0-Code", "description": "豆包编程模型", "is_main": True},
            {"platform": "ali-bailian", "name": "qwen3.5-plus", "description": "千问主力模型", "is_main": True},
            {"platform": "ali-bailian", "name": "qwen3-max", "description": "千问顶级模型", "is_main": False},
            {"platform": "tencent-cloud", "name": "HY 2.0", "description": "腾讯自研模型", "is_main": True},
        ]

        for md in models_data:
            platform = platform_map[md.pop("platform")]
            model = Model(platform_id=platform.id, **md)
            db.add(model)

        db.flush()

        tool_compat_data = [
            {"platform": "zhipu-glm", "tool": "Claude Code", "supported": True, "category": "official"},
            {"platform": "zhipu-glm", "tool": "Cline", "supported": True, "category": "vscode_extension"},
            {"platform": "zhipu-glm", "tool": "Cursor", "supported": True, "category": "ai_editor"},
            {"platform": "zhipu-glm", "tool": "Kilo Code", "supported": True, "category": "vscode_extension"},
            {"platform": "minimax", "tool": "Claude Code", "supported": True, "category": "official"},
            {"platform": "minimax", "tool": "Cline", "supported": True, "category": "vscode_extension"},
            {"platform": "minimax", "tool": "Cursor", "supported": True, "category": "ai_editor"},
            {"platform": "minimax", "tool": "Codex CLI", "supported": True, "category": "cli"},
            {"platform": "kimi", "tool": "Kimi CLI", "supported": True, "category": "cli"},
            {"platform": "volcano-ark", "tool": "Claude Code", "supported": True, "category": "official"},
            {"platform": "volcano-ark", "tool": "Cline", "supported": True, "category": "vscode_extension"},
            {"platform": "ali-bailian", "tool": "Claude Code", "supported": True, "category": "official"},
            {"platform": "ali-bailian", "tool": "Qwen Code", "supported": True, "category": "official"},
        ]

        for td in tool_compat_data:
            platform = platform_map[td["platform"]]
            tc = ToolCompatibility(
                platform_id=platform.id,
                tool_name=td["tool"],
                tool_category=td["category"],
                is_supported=td["supported"]
            )
            db.add(tc)

        platforms_ai_ide = [
            Platform(
                category_id=categories[1].id,
                name="Trae",
                slug="trae",
                website="https://www.trae.ai",
                description="字节跳动 AI IDE，集成豆包模型",
                sort_order=1
            ),
            Platform(
                category_id=categories[1].id,
                name="Qoder",
                slug="qoder",
                website="https://qoder.io",
                description="AI 编程助手",
                sort_order=2
            ),
            Platform(
                category_id=categories[1].id,
                name="CodeBuddy",
                slug="codebuddy",
                website="https://codebuddy.com",
                description="AI 代码助手",
                sort_order=3
            ),
        ]
        db.add_all(platforms_ai_ide)
        db.flush()

        aiide_products = [
            AIIDEProduct(
                platform_id=platforms_ai_ide[0].id,
                name="Trae IDE",
                version="1.0",
                pricing_model="free",
                price_monthly=0,
                description="字节跳动国产 AI IDE",
                website="https://www.trae.ai",
                is_active=True
            ),
            AIIDEProduct(
                platform_id=platforms_ai_ide[1].id,
                name="Qoder",
                version="1.0",
                pricing_model="freemium",
                price_monthly=0,
                description="AI 编程助手",
                website="https://qoder.io",
                is_active=True
            ),
            AIIDEProduct(
                platform_id=platforms_ai_ide[2].id,
                name="CodeBuddy",
                version="1.0",
                pricing_model="freemium",
                price_monthly=0,
                description="AI 代码助手",
                website="https://codebuddy.com",
                is_active=True
            ),
        ]
        db.add_all(aiide_products)
        db.flush()

        aiide_features = [
            {"product": "Trae IDE", "key": "completion", "value": "true"},
            {"product": "Trae IDE", "key": "chat", "value": "true"},
            {"product": "Trae IDE", "key": "refactor", "value": "true"},
            {"product": "Trae IDE", "key": "debug_assist", "value": "true"},
            {"product": "Trae IDE", "key": "git_integration", "value": "true"},
            {"product": "Trae IDE", "key": "extension", "value": "true"},
            {"product": "Trae IDE", "key": "languages", "value": "50+"},
            {"product": "Qoder", "key": "completion", "value": "true"},
            {"product": "Qoder", "key": "chat", "value": "true"},
            {"product": "CodeBuddy", "key": "completion", "value": "true"},
            {"product": "CodeBuddy", "key": "chat", "value": "true"},
        ]

        product_map = {p.name: p for p in aiide_products}
        for af in aiide_features:
            product = product_map[af["product"]]
            feature = Feature(
                entity_type="aiide_product",
                entity_id=product.id,
                feature_key=af["key"],
                feature_value=af["value"]
            )
            db.add(feature)

        platforms_llm = [
            Platform(
                category_id=categories[2].id,
                name="豆包",
                slug="doubao",
                website="https://www.volcengine.com",
                description="字节跳动大语言模型",
                sort_order=1
            ),
            Platform(
                category_id=categories[2].id,
                name="千问",
                slug="qwen",
                website="https://www.qwen.ai",
                description="阿里云大语言模型",
                sort_order=2
            ),
            Platform(
                category_id=categories[2].id,
                name="Kimi",
                slug="kimi-llm",
                website="https://www.moonshot.cn",
                description="月之暗面大语言模型",
                sort_order=3
            ),
        ]
        db.add_all(platforms_llm)
        db.flush()

        llm_providers = [
            LLMProvider(
                platform_id=platforms_llm[0].id,
                name="豆包",
                model_name="Doubao-pro",
                model_type="chat",
                context_length=128000,
                pricing_input=0.001,
                pricing_output=0.002,
                api_endpoint="https://ark.cn-beijing.volces.com/api/v3",
                api_docs_url="https://www.volcengine.com/docs/82379/1163455",
                is_active=True
            ),
            LLMProvider(
                platform_id=platforms_llm[1].id,
                name="千问",
                model_name="qwen-plus",
                model_type="chat",
                context_length=128000,
                pricing_input=0.002,
                pricing_output=0.006,
                api_endpoint="https://dashscope.aliyuncs.com/api/v1",
                api_docs_url="https://help.aliyun.com/zh/dashscope/",
                is_active=True
            ),
            LLMProvider(
                platform_id=platforms_llm[2].id,
                name="Kimi",
                model_name="moonshot-v1-128k",
                model_type="chat",
                context_length=128000,
                pricing_input=0.012,
                pricing_output=0.012,
                api_endpoint="https://api.moonshot.cn/v1",
                api_docs_url="https://platform.moonshot.cn/docs",
                is_active=True
            ),
        ]
        db.add_all(llm_providers)
        db.flush()

        llm_features = [
            {"provider": "Doubao-pro", "key": "multimodal", "value": "false"},
            {"provider": "Doubao-pro", "key": "function_call", "value": "true"},
            {"provider": "Doubao-pro", "key": "streaming", "value": "true"},
            {"provider": "qwen-plus", "key": "multimodal", "value": "true"},
            {"provider": "qwen-plus", "key": "function_call", "value": "true"},
            {"provider": "qwen-plus", "key": "streaming", "value": "true"},
            {"provider": "moonshot-v1-128k", "key": "multimodal", "value": "false"},
            {"provider": "moonshot-v1-128k", "key": "function_call", "value": "true"},
            {"provider": "moonshot-v1-128k", "key": "streaming", "value": "true"},
        ]

        provider_map = {p.model_name: p for p in llm_providers}
        for lf in llm_features:
            provider = provider_map[lf["provider"]]
            feature = Feature(
                entity_type="llm_provider",
                entity_id=provider.id,
                feature_key=lf["key"],
                feature_value=lf["value"]
            )
            db.add(feature)

        db.commit()
        print("数据初始化成功！")

    except Exception as e:
        db.rollback()
        print(f"数据初始化失败: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
    seed_data()
