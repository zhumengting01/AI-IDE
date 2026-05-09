from typing import Dict, List, Any
from bs4 import BeautifulSoup
from app.crawler.base import BaseCrawler, CrawlerResult


class TraeCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://www.trae.ai")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        features = soup.find_all("div", class_="feature-item")

        for feature in features:
            name = feature.find("h3")
            desc = feature.find("p")

            if name:
                data.append({
                    "product": "Trae",
                    "name": name.text.strip(),
                    "description": desc.text.strip() if desc else ""
                })

        return data


class QoderCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://qoder.io")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        pricing_cards = soup.find_all("div", class_="pricing-card")

        for card in pricing_cards:
            name = card.find("h3")
            price = card.find("span", class_="price")

            if name:
                data.append({
                    "product": "Qoder",
                    "name": name.text.strip(),
                    "price": price.text.strip() if price else "免费"
                })

        return data


class CodeBuddyCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("https://codebuddy.com")

    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        data = []
        feature_sections = soup.find_all("section", class_="feature")

        for section in feature_sections:
            title = section.find("h2")
            desc = section.find("p")

            if title:
                data.append({
                    "product": "CodeBuddy",
                    "name": title.text.strip(),
                    "description": desc.text.strip() if desc else ""
                })

        return data
