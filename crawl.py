from urllib.parse import urlsplit, urljoin
from bs4 import BeautifulSoup, Tag
import sys
import requests

def normalize_url(url: str) -> str:
    split_url = urlsplit(url)
    normalized_url = split_url.netloc + split_url.path
    normalized_url = normalized_url.rstrip("/")
    return normalized_url.lower()


def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    header = soup.find("h1")
    if header is not None:
        return header.get_text()
    elif soup.find("h2") is not None:
        return soup.find("h2").get_text()
    else:
        return ""

def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, 'html.parser')
    if soup.find("main") is not None:
        paragraph_in_main = soup.find("main").find("p")
        if paragraph_in_main is not None:
            return paragraph_in_main.get_text()

    if soup.find("p") is not None:
        return soup.find("p").get_text()
    else:
        return ""

def get_urls_from_html(html: str, base_url: str) -> list[str]:
    soup = BeautifulSoup(html, 'html.parser')
    link_list = soup.find_all("a")
    url_list = []
    for link in link_list:
        url_list.append(urljoin(base_url, link.get("href")))
    return url_list

def get_images_from_html(html: str, base_url: str) -> list[str]:
    soup = BeautifulSoup(html, 'html.parser')
    image_list = soup.find_all("img")
    image_source_list = []
    for image in image_list:
        if image.get("src"):
            image_source_list.append(urljoin(base_url, image.get("src")))
    return image_source_list

def extract_page_data(html: str, page_url: str):
    page_info = {"url": page_url}
    page_info["heading"] = get_heading_from_html(html)
    page_info["first_paragraph"] = get_first_paragraph_from_html(html)
    page_info["outgoing_links"] = get_urls_from_html(html, page_url)
    page_info["image_urls"] = get_images_from_html(html, page_url)
    return page_info

def get_html(url):
    try:
        request = requests.get(url, headers={"User-Agent": "BootCrawler/1.0"})
    except Exception as e:
        print(f"Error while fetching {url}: {e}")
        return
    if request.status_code >= 400:
        raise Exception(f"HTTP status code {request.status_code}")
    if not "text/html" in request.headers["content-type"]:
        raise Exception(f'Content type is {request.headers["content-type"]} rather than text/html')

    return request.text
