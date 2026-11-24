import aiohttp
import asyncio
from urllib.parse import urlsplit

class AsyncCrawler:
    def __init__(self, base_url: str, max_concurrency: int = 1):
        self.base_url = base_url
        self.base_domain = urlsplit(base_url).netloc
        self.page_data = {}
        self.visited = set()
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if normalized_url in self.visited:
                return False
            else:
                self.visited.add(normalized_url)
                return True

    async def get_html(self, url):
        async with self.session.get(url, headers={"User-Agent": "BootCrawler/1.0"}) as request:
            if request.status >= 400:
                raise Exception(f"HTTP status code {request.status}")
            if not "text/html" in request.headers["content-type"]:
                raise Exception(f'Content type is {request.headers["content-type"]} rather than text/html')
            return await request.text()
