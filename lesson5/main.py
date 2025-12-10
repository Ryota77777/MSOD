from mvideo_db import init_db, save_product
from parser_mvideo import get_top_selling_products

if __name__ == "__main__":
    print("Создание базы...")
    init_db()

    print("Получаем товары 'Хиты продаж' через Selenium...")
    items = get_top_selling_products()
    print(f"Получено товаров: {len(items)}")

    print("\nСохраняем в базу...\n")
    for product in items:
        save_product(product)

    print("\nГотово! Данные в mvideo.db")


