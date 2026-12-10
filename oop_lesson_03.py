class Crawler:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.status = "idle"

    def start(self):
        self.status = "running"
        print(f'{self.name} is Running')

class HttpCrawler(Crawler):
    def __init__(self, name, url, timeout = 30):
        super().__init__(name, url)
        self.timeout = timeout


apanibos = HttpCrawler(
    'lynxcrawl', 'x.com', 10
)

apanibos.start()
print(apanibos.name)
print(apanibos.status)
print(apanibos.timeout)