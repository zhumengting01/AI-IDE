from typing import Dict, List, Any
from bs4 import BeautifulSoup
from app.crawler.base import BaseCrawler, CrawlerResult


class GLMCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://glm.cn")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        pricing_section = soup.find_all("div", class_="pricing-card")

        for card in pricing_section:
            plan_name = card.find("h3")
            price = card.find("span", class_="price")
            features = card.find_all("li")

            if plan_name and price:
                data.append({
                    "platform": "智谱 GLM",
                    "name": plan_name.text.strip(),
                    "price_monthly": self._extract_price(price.text),
                    "features": [f.text.strip() for f in features]
                })

        return data

    def _extract_price(self, text: str) -> float:
        import re
        match = re.search(r"[\d.]+", text.replace("¥", "").replace("元", ""))
        return float(match.group()) if match else 0.0


class MiniMaxCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.minimax.com")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        plan_cards = soup.find_all("div", class_="plan-card")

        for card in plan_cards:
            name = card.find("h3")
            price = card.find("span", class_="price-value")
            limits = card.find_all("div", class_="limit-item")

            if name and price:
                data.append({
                    "platform": "MiniMax",
                    "name": name.text.strip(),
                    "price_monthly": self._extract_price(price.text),
                    "limits": [l.text.strip() for l in limits]
                })

        return data

    def _extract_price(self, text: str) -> float:
        import re
        match = re.search(r"[\d.]+", text)
        return float(match.group()) if match else 0.0


class KimiCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.moonshot.cn")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        pricing_tables = soup.find_all("table", class_="pricing-table")

        for table in pricing_tables:
            rows = table.find_all("tr")
            for row in rows:
                cols = row.find_all("td")
                if len(cols) >= 2:
                    data.append({
                        "platform": "Kimi",
                        "name": cols[0].text.strip(),
                        "price": cols[1].text.strip()
                    })

        return data


class VolcanoCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.volcengine.com")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        product_cards = soup.find_all("div", class_="product-card")

        for card in product_cards:
            name = card.find("h4")
            price = card.find("span", class_="price")
            desc = card.find("p", class_="description")

            if name:
                data.append({
                    "platform": "火山引擎方舟",
                    "name": name.text.strip(),
                    "price": price.text.strip() if price else "待定",
                    "description": desc.text.strip() if desc else ""
                })

        return data


class BailianCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.bailian.cn")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        plan_items = soup.find_all("div", class_="plan-item")

        for item in plan_items:
            name = item.find("h3")
            price = item.find("span", class_="amount")
            features = item.find_all("li")

            if name and price:
                data.append({
                    "platform": "阿里云百炼",
                    "name": name.text.strip(),
                    "price_monthly": self._extract_price(price.text),
                    "features": [f.text.strip() for f in features]
                })

        return data

    def _extract_price(self, text: str) -> float:
        import re
        match = re.search(r"[\d.]+", text)
        return float(match.group()) if match else 0.0


class TencentCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://cloud.tencent.com")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        pricing_blocks = soup.find_all("div", class_="pricing-block")

        for block in pricing_blocks:
            name = block.find("h3")
            price = block.find("span", class_="price")
            features = block.find_all("li")

            if name:
                data.append({
                    "platform": "腾讯云",
                    "name": name.text.strip(),
                    "price": price.text.strip() if price else "待定",
                    "features": [f.text.strip() for f in features]
                })

        return data
