from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule 

class ArticleSpider(CrawlSpider):
    name = "Articles"
    allowed_domains =["wikipedia.org"]
    start_urls =['https://en.wikipedia.org/wiki/Benevolent_dictator_for_life']
    rules = [
        Rule(
            LinkExtractor(allow='(/wiki/)(?!:).*$'),
            callback='parse_items',
            follow=True,
            cb_kwargs={'is_article':True}
        ),
        Rule(
            LinkExtractor(allow=r'.*'),
            callback='parse_items',
            cb_kwargs={"is_article": False}
        )
    ]

    def parse_items(self, response, is_article):
        print(response.url)

        title = response.css('span.mw-page-title-main::text').extract_first()
        if is_article:
            url = response.url
            text = response.xpath('//div[@id="mw-content-text"]//text()').extract()
            last_updated = response.css(
                'li#footer-info-lastmod::text'
            ).extract_first()

            last_updated = last_updated.replace("This page was last edited on ", "")
            print(f'URL is: {url}')
            print(f'Title is: {title}')
            print(f'Last updated: {last_updated}')

        else:
            print(f"This is not an article: {title}")
        