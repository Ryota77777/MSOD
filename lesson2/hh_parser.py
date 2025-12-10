import requests
from bs4 import BeautifulSoup, Comment
import pandas as pd
import re

def salary_parser(text):
    # нормализуем пробелы
    text = text.replace("\u202f", " ").replace("\xa0", " ")

    # вытягиваем валюту
    if "₽" in text or "руб" in text.lower():
        currency = "RUR"
    elif "$" in text:
        currency = "USD"
    elif "€" in text:
        currency = "EUR"
    else:
        currency = None

    # оставим только цифры, тире и слова от/до
    clean = re.sub(r"[^\d–\-доот]", " ", text.lower())
    clean = re.sub(r"\s+", " ", clean)

    min_salary = max_salary = None

    # от X до Y
    m = re.search(r"от\s*(\d+)\s*до\s*(\d+)", clean)
    if m:
        return int(m.group(1)), int(m.group(2)), currency

    # X–Y
    m = re.search(r"(\d+)\s*[–\-]\s*(\d+)", clean)
    if m:
        return int(m.group(1)), int(m.group(2)), currency

    # от X
    m = re.search(r"от\s*(\d+)", clean)
    if m:
        return int(m.group(1)), None, currency

    # до X
    m = re.search(r"до\s*(\d+)", clean)
    if m:
        return None, int(m.group(1)), currency

    # просто одно число
    m = re.search(r"(\d+)", clean)
    if m:
        return int(m.group(1)), int(m.group(1)), currency

    return None, None, currency


vacancy = input('Введите должность: ')
pages = int(input("Сколько страниц парсить: "))

url = "https://hh.ru/search/vacancy"
headers = {
    'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

vacancies = []

for page in range(pages):
    params = {"text": vacancy, "page": page}
    print(f"Парсим страницу {page+1}/{pages}...")

    response = requests.get(url, headers=headers, params=params)
    print(f"Страница {page+1}, статус код: {response.status_code}")
    print(response.url)  # покажет URL, который реально запросился
    print(response.text[:1000])  # первые 1000 символов HTML



    if response.status_code != 200:
        print(f"Страница {page+1} не доступна, код: {response.status_code}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.find_all('div', attrs={'data-qa': 'vacancy-serp__vacancy'})
    print(f"Найдено вакансий на странице {page+1}: {len(items)}")

    for item in items:
        title_tag = item.find('span', attrs={'data-qa':'serp-item__title-text'})
        print(title_tag)  # проверяем, найден ли элемент
        if title_tag:
           print(title_tag.text)

        if not title_tag:
            continue
        title = title_tag.text

        link_tag = item.find('a', href=True)
        link = link_tag['href'] if link_tag else None
 
        salary_min = salary_max = currency = None   # всегда сбрасываем перед обработкой

       # ищем блок с зарплатой по классу compensation-labels--
        salary_block = item.find("div", class_=lambda c: c and c.startswith("compensation-labels--"))

        if salary_block:
         # ищем первый span, где есть символ валюты
            spans = salary_block.find_all("span")

            for sp in spans:
                txt = sp.get_text(" ", strip=True)
                if any(cur in txt for cur in ["₽", "$", "€"]):
                    salary_text = txt
                    break
                else:
                    salary_text = None

            if salary_text:
                print("RAW:", salary_text)
                salary_min, salary_max, currency = salary_parser(salary_text)
                print("Parsed:", salary_min, salary_max, currency)
            else:
                print("ЗП не найдена среди span!")
        else:
            print("Блок зарплаты не найден!")



        vacancies.append({
            "title": title,
            "salary_min": salary_min,
            "salary_max": salary_max,
            "currency": currency,
            "link": link,
            "source": "hh.ru"
        })

        print("Vacancy added:", vacancies[-1])


df = pd.DataFrame(vacancies)
print(df.head())  # первые 5 строк
print(df.columns)  # колонки
print(len(df))  # количество вакансий
print(df)
df.to_json("vacancies.json", orient="records", force_ascii=False, indent=2)
df.to_csv("vacancies.csv", index=False)




     




