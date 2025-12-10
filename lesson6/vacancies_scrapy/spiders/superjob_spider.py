import scrapy
from vacancies_scrapy.items import VacancyItem
import re
import urllib.parse

class SuperjobSpider(scrapy.Spider):
    name = "superjob"
    allowed_domains = ["superjob.ru"]

    def __init__(self, vacancy="Python", pages=1, **kwargs):
        super().__init__(**kwargs)
        self.vacancy = vacancy
        self.pages = int(pages)

    def start_requests(self):
        params = {"keywords": self.vacancy, "page": "1"}
        url = f"https://www.superjob.ru/vacancy/search/?{urllib.parse.urlencode(params)}"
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
        items = response.css('div.f-test-vacancy-item')
        for item in items:
            title_tag = item.css('a._6AfZ9')
            title = title_tag.css('::text').get() if title_tag else None
            link = title_tag.css('::attr(href)').get() if title_tag else None
            link = f"https://www.superjob.ru{link}" if link else None

            salary_text = item.css('span._1OuF_::text').get()
            salary_min, salary_max, currency = self.salary_parser(salary_text) if salary_text else (None, None, None)

            if title and link:  # проверяем, чтобы не отдавать пустой item
                yield VacancyItem(
                    title=title,
                    salary_min=salary_min,
                    salary_max=salary_max,
                    currency=currency,
                    link=link,
                    source="superjob.ru"
                )

        # Пагинация: идем по ссылке "следующая страница"
        if self.pages > 1:
            next_page = response.css('a[f-test-pagination-next]::attr(href)').get()
            if next_page:
                self.pages -= 1
                yield response.follow(
                    next_page,
                    callback=self.parse,
                    headers={
                        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                                      "Chrome/120.0.0.0 Safari/537.36"
                    }
                )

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


