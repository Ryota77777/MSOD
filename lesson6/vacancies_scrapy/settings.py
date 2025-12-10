BOT_NAME = "vacancies_scrapy"
SPIDER_MODULES = ["vacancies_scrapy.spiders"]
NEWSPIDER_MODULE = "vacancies_scrapy.spiders"

ROBOTSTXT_OBEY = False


ITEM_PIPELINES = {
    "vacancies_scrapy.pipelines.SQLitePipeline": 300,
}

DOWNLOAD_DELAY = 1
