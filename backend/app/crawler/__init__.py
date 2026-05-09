from app.crawler.base import BaseCrawler, CrawlerResult
from app.crawler.coding_plan import (
    GLMCrawler, MiniMaxCrawler, KimiCrawler,
    VolcanoCrawler, BailianCrawler, TencentCrawler
)
from app.crawler.ai_ide import TraeCrawler, QoderCrawler, CodeBuddyCrawler
from app.crawler.llm import DoubaoCrawler, QwenLLMCrawler, KimiLLMCrawler


CRAWLER_REGISTRY = {
    "coding_plan": {
        "glm": GLMCrawler,
        "minimax": MiniMaxCrawler,
        "kimi": KimiCrawler,
        "volcano": VolcanoCrawler,
        "bailian": BailianCrawler,
        "tencent": TencentCrawler,
    },
    "ai_ide": {
        "trae": TraeCrawler,
        "qoder": QoderCrawler,
        "codebuddy": CodeBuddyCrawler,
    },
    "llm": {
        "doubao": DoubaoCrawler,
        "qwen": QwenLLMCrawler,
        "kimi": KimiLLMCrawler,
    }
}


def get_crawler(category: str, platform: str) -> BaseCrawler:
    if category not in CRAWLER_REGISTRY:
        raise ValueError(f"未知分类: {category}")
    if platform not in CRAWLER_REGISTRY[category]:
        raise ValueError(f"未知平台: {platform}")
    return CRAWLER_REGISTRY[category][platform]()


def run_crawler(category: str, platform: str) -> CrawlerResult:
    crawler = get_crawler(category, platform)
    return crawler.run()
