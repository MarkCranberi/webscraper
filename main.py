import sys
import asyncio
from tkinter.constants import PAGES
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data, get_html
from crawl_page import crawl_page
from AsyncCrawler import crawl_site_async
from json_report import write_json_report

import inspect




async def main():
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)
    if len(sys.argv) > 4:
        print("too many arguments provided")
        sys.exit(1)
    else:
        url = sys.argv[1]
        max_concurrency = int(sys.argv[2]) or 5
        max_pages = int(sys.argv[3]) or 10
        print(f"starting crawl of {url}")
        page_data = await crawl_site_async(url, max_concurrency, max_pages)
        print(f"fetched data from {len(page_data)} pages")
        write_json_report(page_data)



if __name__ == "__main__":
    asyncio.run(main())
