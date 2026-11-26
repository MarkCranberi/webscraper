import aiohttp
import asyncio
from urllib.parse import urlsplit
from crawl import normalize_url, extract_page_data

class AsyncCrawler:
    def __init__(self, base_url: str, max_concurrency: int = 5, max_pages: int = 50):
        self.base_url = base_url
        self.base_domain = urlsplit(base_url).netloc
        self.page_data = {}
        self.visited = set()
        self.lock = asyncio.Lock()
        self.max_concurrency = max_concurrency
        self.max_pages = max_pages
        self.all_tasks = set()
        self.should_stop = False
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    async def add_page_visit(self, normalized_url):
        async with self.lock:
            if self.should_stop == True:
                return False
            if normalized_url in self.visited:
                return False
            if len(self.visited) >= self.max_pages:
                self.should_stop = True
                print("Reached maximum number of pages to crawl.")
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

    async def crawl_page(self, current_url: str):
        if self.should_stop:
            return
        url_key = normalize_url(current_url)
        if urlsplit(current_url).netloc != self.base_domain:
            return
        if not await self.add_page_visit(url_key):
            return
        async with self.semaphore:
            try:
                print(f"getting html from {current_url}")
                current_html = await self.get_html(current_url)
            except Exception as e:
                print(e)
                return

            current_page_data = extract_page_data(current_html, current_url)
            async with self.lock:
                self.page_data[url_key] = current_page_data
        tasks = []
        for link in current_page_data["outgoing_links"]:
            task = asyncio.create_task(self.crawl_page(link))
            tasks.append(task)
            self.all_tasks.add(task)
        if tasks:
            try:
                await asyncio.gather(*tasks)
            finally:
                for task in tasks:
                    self.all_tasks.remove(task)
        return

    async def crawl(self):
        await self.crawl_page(self.base_url)
        return self.page_data


async def crawl_site_async(base_url, max_concurrency, max_pages):
    async with AsyncCrawler(base_url, max_concurrency, max_pages) as crawler:
        page_data = await crawler.crawl()
    return page_data
