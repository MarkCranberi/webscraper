import sys
from tkinter.constants import PAGES
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data, get_html
from crawl_page import crawl_page


def main():
    if len(sys.argv) < 2:
        print("no website provided")
        sys.exit(1)
    if len(sys.argv) > 2:
        print("too many arguments provided")
        sys.exit(1)
    else:
        url = sys.argv[1]
        print(f"starting crawl of {url}")
        page_data = crawl_page(url)
        print(f"found data for {len(page_data)} pages")
        for key in page_data:
            print(page_data[key])



if __name__ == "__main__":
    main()
