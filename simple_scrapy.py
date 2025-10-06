# simple_scrapy
import scrapy
from scrapy.crawler import CrawlerProcess

class SimpleQuotesSpider(scrapy.Spider):
    name = "simple_quotes"
    start_urls = ['http://quotes.toscrape.com/']

    def parse(self, response):
        for quote in response.css("div.quote"):
            text = quote.css("span.text::text").get()
            author = quote.css("small.author::text").get()
            tags = quote.css("div.tags a.tag::text").getall()
            print(f"Quote: {text}\nAuthor: {author}\nTags: {tags}\n")

# Run the spider
process = CrawlerProcess()
process.crawl(SimpleQuotesSpider)
process.start()
