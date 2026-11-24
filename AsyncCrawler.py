import aiohttp
import asyncio

class AsyncCrawler:
    def __init__(self, base_url: str, base_domain: str, page_data: dict, visited: set, max_concurrency: int):
        self.base_url = base_url
        self.base_domain = base_domain #should this be a separate input, or extract netloc from base_url?
        self.page_data = page_data
        self.visited = visited
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = aiohttp.ClientSession()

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
