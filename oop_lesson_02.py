class Crawler:
    def __init__(self, name, url, max_pages = 5):
        self.name = name
        self.url = url
        self.max_pages = max_pages
        self.status = "idle"

        self.__pages_crawled = 0

    def crawl_page(self):
        self.status = "Activated"
        #$print(f'{self.name} mode on aktif')
        if self.__pages_crawled < self.max_pages:
            self.__pages_crawled += 1
            print("berhasil ambil satu")
        else:
            print("batas sudah tercapai")

    def get_progress(self):
        return self.__pages_crawled

crawler = Crawler(
    "lynxcrawl", "x.com", 3
)

crawler.crawl_page()
crawler.crawl_page()
crawler.crawl_page()
print(crawler.get_progress())