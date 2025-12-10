from parser_lenta import parse_lenta
from parser_mail import parse_mail


from lesson3.db import init_db, save_news

if __name__ == "__main__":
    init_db()

    print("\nПарсинг Lenta.ru...")
    news_lenta = parse_lenta()
    save_news(news_lenta)

    print("Парсинг Mail.ru...")
    news_mail = parse_mail()
    save_news(news_mail)

    print("\nГотово! Все новости сохранены в news.db")