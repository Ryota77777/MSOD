import scrapy

class VacancyItem(scrapy.Item):
    title = scrapy.Field()
    salary_min = scrapy.Field()
    salary_max = scrapy.Field()
    currency = scrapy.Field()
    link = scrapy.Field()
    source = scrapy.Field()
