from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data, get_html

def crawl_page(base_url, current_url=None, page_data=None):
    if page_data is None:
        page_data = {}
    if current_url is None:
        current_url = base_url
    if not normalize_url(base_url) in normalize_url(current_url):
        #print(f"{current_url} is not in the domain {base_url}")
        return page_data
    url_key = normalize_url(current_url)
    if url_key in page_data:
            return page_data
    current_html = get_html(current_url)
    print(f"getting html from {current_url}")
    #assuming all goes well with the request - some kind of error resolver?
    current_page_data = extract_page_data(current_html, current_url)
    page_data[url_key] = current_page_data
    for link in current_page_data["outgoing_links"]:
        page_data = crawl_page(base_url, link, page_data)
    return page_data
