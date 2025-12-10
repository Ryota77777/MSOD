import scrapy
from vacancies_scrapy.items import VacancyItem
import re
import urllib.parse

class HhSpider(scrapy.Spider):
    name = "hh"
    allowed_domains = ["hh.ru"]

    def __init__(self, vacancy="Python", pages=1, **kwargs):
        super().__init__(**kwargs)
        self.vacancy = vacancy
        self.pages = int(pages)

    

    def start_requests(self):
        for page in range(self.pages):
            params = {"text": self.vacancy, "page": str(page)}
            url = f"https://hh.ru/search/vacancy?{urllib.parse.urlencode(params)}"
            yield scrapy.Request(
                url,
                callback=self.parse,
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                 "AppleWebKit/537.36 (KHTML, like Gecko) "
                                 "Chrome/120.0.0.0 Safari/537.36"
            }
        )


    def parse(self, response):
        items = response.css('div[data-qa="vacancy-serp__vacancy"]')
        for item in items:
            title = item.css('span[data-qa="serp-item__title-text"]::text').get()
            link = item.css('a::attr(href)').get()
            salary_text = item.css('div[class^="compensation-labels--"] span::text').get()
            salary_min, salary_max, currency = self.salary_parser(salary_text) if salary_text else (None, None, None)

            vacancy_item = VacancyItem(
                title=title,
                salary_min=salary_min,
                salary_max=salary_max,
                currency=currency,
                link=link,
                source="hh.ru"
            )
            yield vacancy_item

    def salary_parser(self, text):
        text = text.replace("\u202f", " ").replace("\xa0", " ")
        if "₽" in text or "руб" in text.lower():
            currency = "RUR"
        elif "$" in text:
            currency = "USD"
        elif "€" in text:
            currency = "EUR"
        else:
            currency = None

        clean = re.sub(r"[^\d–\-доот]", " ", text.lower())
        clean = re.sub(r"\s+", " ", clean)

        m = re.search(r"от\s*(\d+)\s*до\s*(\d+)", clean)
        if m: return int(m.group(1)), int(m.group(2)), currency
        m = re.search(r"(\d+)\s*[–\-]\s*(\d+)", clean)
        if m: return int(m.group(1)), int(m.group(2)), currency
        m = re.search(r"от\s*(\d+)", clean)
        if m: return int(m.group(1)), None, currency
        m = re.search(r"до\s*(\d+)", clean)
        if m: return None, int(m.group(1)), currency
        m = re.search(r"(\d+)", clean)
        if m: return int(m.group(1)), int(m.group(1)), currency
        return None, None, currency
