import requests
from lxml import html

def parse_mail():
    print("Запрашиваем страницу news.mail.ru...")
    url = "https://news.mail.ru/"
    response = requests.get(url)

    print("Статус ответа:", response.status_code)
    if response.status_code != 200:
        print("Ошибка загрузки страницы")
        return []

    dom = html.fromstring(response.text)

    print("Ищем элементы по XPath...")
    items = dom.xpath('//div[@data-logger="news__FeedMainItem"]')
    print("Найдено элементов:", len(items))

    news_list = []

    for idx, item in enumerate(items):
        print(f"\n----- Новость {idx+1} -----")

        # --- Заголовок ---
        title = item.xpath('.//h3[@data-qa="Title"]/a/text()')
        print("Заголовок raw:", title)

        if not title:
            print("Нет заголовка — пропуск")
            continue

        title = title[0].strip()
        print("Заголовок:", title)

        # --- Ссылка ---
        link_raw = item.xpath('.//h3[@data-qa="Title"]/a/@href')
        print("Ссылка raw:", link_raw)

        if not link_raw:
            print("Нет ссылки — пропуск")
            continue

        link = link_raw[0]
        if link.startswith('/'):
            link = "https://news.mail.ru" + link

        print("Ссылка:", link)

        # --- Дата ---
        date_raw = item.xpath('.//time/@datetime')
        print("Дата raw:", date_raw)

        pub_date = date_raw[0] if date_raw else None
        print("Дата публикации:", pub_date)

        news_list.append({
            "source": "Mail.ru",
            "title": title,
            "link": link,
            "pub_date": pub_date
        })

    print("\nИТОГ: собрано новостей:", len(news_list))
    return news_list

