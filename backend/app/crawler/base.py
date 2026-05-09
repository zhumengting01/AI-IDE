import random
import time
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent


@dataclass
class CrawlerResult:
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class BaseCrawler(ABC):
    def __init__(self, source_url: str):
        self.source_url = source_url
        self.ua = UserAgent()
        self.session = requests.Session()
        self._setup_session()

    def _setup_session(self):
        self.session.headers.update({
            "User-Agent": self.ua.random,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
        })

    def _random_delay(self, min_sec: float = 3, max_sec: float = 5):
        time.sleep(random.uniform(min_sec, max_sec))

    def _refresh_user_agent(self):
        self.session.headers["User-Agent"] = self.ua.random

    def fetch_page(self, url: str, retries: int = 3) -> Optional[BeautifulSoup]:
        for attempt in range(retries):
            try:
                self._random_delay()
                self._refresh_user_agent()
                response = self.session.get(url, timeout=30)
                response.raise_for_status()
                return BeautifulSoup(response.text, "lxml")
            except requests.RequestException as e:
                print(f"请求失败 (尝试 {attempt + 1}/{retries}): {url}, 错误: {e}")
                if attempt == retries - 1:
                    return None
        return None

    @abstractmethod
    def parse(self, soup: BeautifulSoup) -> List[Dict[str, Any]]:
        pass

    def run(self) -> CrawlerResult:
        soup = self.fetch_page(self.source_url)
        if soup is None:
            return CrawlerResult(
                success=False,
                message=f"无法获取页面: {self.source_url}",
                error="请求失败"
            )
        try:
            data = self.parse(soup)
            return CrawlerResult(
                success=True,
                message="爬取成功",
                data={"items": data}
            )
        except Exception as e:
            return CrawlerResult(
                success=False,
                message=f"解析失败: {str(e)}",
                error=str(e)
            )
