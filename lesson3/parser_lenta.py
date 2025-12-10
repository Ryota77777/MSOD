import requests
from lxml import html

def parse_lenta():
    print("Запрашиваем страницу lenta.ru...")
    url = "https://lenta.ru/"
    response = requests.get(url)

    print("Статус:", response.status_code)
    if response.status_code != 200:
        print("Ошибка загрузки страницы")
        return []

    dom = html.fromstring(response.text)

    print("Ищем секции основной страницы...")
    sections = dom.xpath('//div[@class="main-page"]/section[@class="main-page__section"]')
    print("Секций найдено:", len(sections))

    news = []

    for section in sections:
        cards = section.xpath(
            './/a[contains(@class,"card-feature") or '
            'contains(@class,"card-big") or '
            'contains(@class,"card-mini") or '
            'contains(@class,"card-wide")]'
        )

        print("  Карточек в секции:", len(cards))

        for card in cards:

            # универсальное поле — ссылка
            href = card.xpath('./@href')
            if not href:
                continue
            href = href[0]
            if href.startswith('/'):
                href = "https://lenta.ru" + href

            cls = card.get("class", "")

            # === FEATURE =====================================================
            if "card-feature" in cls:
                title = card.xpath('.//h3[@class="card-feature__title"]/text()')
                if not title:
                    continue
                title = title[0].strip()
                date  = card.xpath('.//time[@class="card-feature__date"]/text()')
                date  = date[0] if date else None

            # === BIG =========================================================
            elif "card-big" in cls:
                title = card.xpath('.//h3[@class="card-big__title"]/text()')
                if not title:
                    continue
                title = title[0].strip()
                date  = card.xpath('.//time[@class="card-big__date"]/text()')
                date  = date[0] if date else None

            # === MINI ========================================================
            elif "card-mini" in cls:
                title = card.xpath('.//h3[@class="card-mini__title"]/text()')
                if not title:
                    continue
                title = title[0].strip()
                date = card.xpath('.//time[@class="card-mini__info-item"]/text()')
                date = date[0] if date else None

            # === WIDE ========================================================
            elif "card-wide" in cls:
                title = card.xpath('.//h3[@class="card-wide__title"]/text()')
                if not title:
                    continue
                title = title[0].strip()
                date = None  # у wide нет даты на карточке

            else:
                continue

            news.append({
                "source": "Lenta.ru",
                "title": title,
                "link": href,
                "pub_date": date
            })

    print("ИТОГО новостей:", len(news))
    return news


