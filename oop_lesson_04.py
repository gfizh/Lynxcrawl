class Crawler:
    def __init__(self, name, url, max_pages = 0):
        self.name = name
        self.url = url
        self.max_pages = max_pages
        self.status = "idle"

    def start(self):
        self.status = "General Crawler started"
        print(f'{self.name}')

class HttpCrawler(Crawler):
    def start(self):
        self.status = "Http Crawler Started"
        print(f'{self.name}')

class BrowserCrawler(Crawler):
    def start(self):
        self.status = "Browser Crawler Started"
        print(f'{self.name}')



crawler_biasa = Crawler

crawler_http = HttpCrawler

crawler_browser = BrowserCrawler

"""
crawler_biasa.start()
print(crawler_biasa.status)
crawler_http.start()
print(crawler_http.status)
crawler_browser.start()
print(crawler_browser.status)
"""

crawlers = [
    crawler_biasa("lynxcrawl", "x.com", 2),
    crawler_http("yakin", "yt.com", 1),
    crawler_browser("scrapy", "xnxx.com", 2)
]

for crawler in crawlers:
    crawler.start()
    status = crawler.status
    print(status)
