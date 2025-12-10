from scrapy.crawler import CrawlerProcess
from vacancies_scrapy.spiders.hh_spider import HhSpider
from vacancies_scrapy.spiders.superjob_spider import SuperjobSpider

vacancy = input("Введите должность: ")
pages = int(input("Сколько страниц парсить: "))
site = input("Сайт (hh/sj): ").lower()

process = CrawlerProcess(settings={
    "ITEM_PIPELINES": {"vacancies_scrapy.pipelines.SQLitePipeline": 300},
    "ROBOTSTXT_OBEY": False
})

if site == "hh":
    process.crawl(HhSpider, vacancy=vacancy, pages=pages)
elif site in ["sj", "superjob"]:
    process.crawl(SuperjobSpider, vacancy=vacancy, pages=pages)

process.start()

