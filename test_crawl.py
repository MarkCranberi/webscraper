import unittest
from crawl import normalize_url, get_heading_from_html, get_first_paragraph_from_html, get_urls_from_html, get_images_from_html, extract_page_data

class TestCrawl(unittest.TestCase):
    def test_normalize_url_typical(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_slash(self):
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_self(self):
        input_url = "www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http(self):
        input_url = "http://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_caps(self):
        input_url = "https://www.BOOT.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_get_html_string_typical(self):
        input_html = """
            <html>
              <body>
                <h1>Welcome to Boot.dev</h1>
                <main>
                  <p>Learn to code by building real projects.</p>
                  <p>This is the second paragraph.</p>
                </main>
              </body>
            </html>
        """
        actual = get_heading_from_html(input_html)
        expected = "Welcome to Boot.dev"
        self.assertEqual(actual, expected)

    def test_get_html_string_h2(self):
        input_html = """
            <html>
              <body>
                <h2>Welcome to Boot.dev</h2>
                <main>
                  <p>Learn to code by building real projects.</p>
                  <p>This is the second paragraph.</p>
                </main>
              </body>
            </html>
        """
        actual = get_heading_from_html(input_html)
        expected = "Welcome to Boot.dev"
        self.assertEqual(actual, expected)

    def test_get_html_string_h1_h2(self):
        input_html = """
            <html>
              <body>
                <h1>Welcome to Boot.dev</h1>
                <main>
                  <p>Learn to code by building real projects.</p>
                  <p>This is the second paragraph.</p>
                </main>
                <h2>Weclome again to Boot.dev</h2>
              </body>
            </html>
        """
        actual = get_heading_from_html(input_html)
        expected = "Welcome to Boot.dev"
        self.assertEqual(actual, expected)

    def test_get_html_string_none(self):
        input_html = """
            <html>
              <body>
                <main>
                  <p>Learn to code by building real projects.</p>
                  <p>This is the second paragraph.</p>
                </main>
              </body>
            </html>
        """
        actual = get_heading_from_html(input_html)
        expected = ""
        self.assertEqual(actual, expected)


    def test_get_first_paragraph_from_html_main_priority(self):
        input_body = """
            <html>
                <body>
                    <p>Outside paragraph.</p>
                    <main>
                        <p>Main paragraph.</p>
                    </main>
                </body>
            </html>
        """
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_main(self):
        input_body = """
            <html>
                <body>
                    <p>Inside paragraph.</p>
                </body>
            </html>
        """
        actual = get_first_paragraph_from_html(input_body)
        expected = "Inside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_p(self):
        input_body = """
            <html>
                <body>
                    <main>
                        <a href="https://www.homestarrunner.com/"> Welcome to Homestar Runner dot net!</a>

                    </main>
                </body>
            </html>
        """
        actual = get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)


    def test_get_urls_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_multi_rel(self):
        input_url = "https://www.homestarrunner.com"
        input_body = """
            <html>
                <body>
                    <main>
                        <a href="toons"> Welcome to Homestar Runner dot net!</a>
                        <a href="/games"> It's dot com!</a>
                    </main>
                </body>
            </html>
        """
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://www.homestarrunner.com/toons", "https://www.homestarrunner.com/games"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_multi_mix(self):
        input_url = "https://www.homestarrunner.com"
        input_body = """
            <html>
                <body>
                    <main>
                        <a href="https://www.homestarrunner.com/toons"> Welcome to Homestar Runner dot net!</a>
                        <a href="/games"> It's dot com!</a>
                    </main>
                </body>
            </html>
        """
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://www.homestarrunner.com/toons", "https://www.homestarrunner.com/games"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="https://crawler-test.com/logo.png"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_multi(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <img src="/logo.png" alt="Logo">
            <a href="/toons">Image here</a>
            <img src="https://crawler-test.com/picture45" alt="IMG">
            </body></html>"""
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png", "https://crawler-test.com/picture45"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_no_src(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <img alt="Logo">
            <a href="/toons">Image here</a>
            <img src="https://crawler-test.com/picture45" alt="IMG">
            </body></html>"""
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/picture45"]
        self.assertEqual(actual, expected)

    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_no_links(self):
        input_html = """
            <html>
              <body>
                <h1>Welcome to Website dot gov</h1>
                <main>
                  <p>It's dot com!</p>
                  <p>This is the second paragraph.</p>
                </main>
                <h2>Weclome again to Website dot gov</h2>
              </body>
            </html>
        """
        actual = extract_page_data(input_html, "https://website.gov")
        expected = {
            "url": "https://website.gov",
            "heading": "Welcome to Website dot gov",
            "first_paragraph": "It's dot com!",
            "outgoing_links": [],
            "image_urls": [],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_no_paragraph(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <img src="/logo.png" alt="Logo">
            <a href="/toons">Image here</a>
            <img src="https://crawler-test.com/picture45.png" alt="IMG">
            </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "",
            "first_paragraph": "",
            "outgoing_links": ["https://crawler-test.com/toons"],
            "image_urls": ["https://crawler-test.com/logo.png", "https://crawler-test.com/picture45.png"],
        }
        self.assertEqual(actual, expected)



if __name__ == "__main__":
    unittest.main()
