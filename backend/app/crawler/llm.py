from typing import Dict, List, Any
from bs4 import BeautifulSoup
from app.crawler.base import BaseCrawler, CrawlerResult


class DoubaoCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.volcengine.com")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        model_cards = soup.find_all("div", class_="model-card")

        for card in model_cards:
            model_name = card.find("h4")
            context = card.find("span", class_="context-length")
            pricing = card.find("span", class_="pricing")

            if model_name:
                data.append({
                    "provider": "豆包",
                    "model_name": model_name.text.strip(),
                    "context_length": context.text.strip() if context else "未知",
                    "pricing": pricing.text.strip() if pricing else "按量计费"
                })

        return data


class QwenLLMCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.qwen.ai")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        pricing_tables = soup.find_all("table", class_="pricing-table")

        for table in pricing_tables:
            rows = table.find_all("tr")
            for row in rows:
                cols = row.find_all("td")
                if len(cols) >= 3:
                    data.append({
                        "provider": "千问",
                        "model_name": cols[0].text.strip(),
                        "input_price": cols[1].text.strip(),
                        "output_price": cols[2].text.strip()
                    })

        return data


class KimiLLMCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://platform.moonshot.cn")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        model_items = soup.find_all("div", class_="model-item")

        for item in model_items:
            name = item.find("h4")
            context = item.find("span", class_="context")
            price = item.find("span", class_="price")

            if name:
                data.append({
                    "provider": "Kimi",
                    "model_name": name.text.strip(),
                    "context_length": context.text.strip() if context else "128K",
                    "pricing": price.text.strip() if price else "按量计费"
                })

        return data
