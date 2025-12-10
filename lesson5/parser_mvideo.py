# parser_mvideo.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time

def get_top_selling_products():
    print("\n=== ШАГ 1. Получаем товары 'Хиты продаж' через Selenium... ===")
    
    # Настройки драйвера
    options = uc.ChromeOptions()
    options.add_argument("--headless")  # если хочешь видеть браузер, убери
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = uc.Chrome(options=options)

    url = "https://www.mvideo.ru/bff/products/listing?category=top-selling&offset=0&limit=30"
    driver.get(url)

    # Ждем загрузки JSON на странице (через JavaScript)
    time.sleep(3)  # небольшая пауза для подгрузки
    
    products = []
    
    try:
        # Находим все карточки товаров
        items = driver.find_elements(By.CSS_SELECTOR, "div.gallery-list-item, div.product-preview")
        print(f"Найдено карточек: {len(items)}")

        for item in items:
            try:
                name_elem = item.find_element(By.CSS_SELECTOR, "a.item-title, a.product-title__text")
                price_elem = item.find_element(By.CSS_SELECTOR, "span.price__main-value, span.product-price__current")
                name = name_elem.text.strip()
                price = price_elem.text.replace(" ", "").strip()
                url_item = name_elem.get_attribute("href")
            except:
                continue

            product = {
                "productId": None,
                "name": name,
                "price": int(price) if price.isdigit() else None,
                "category": None,
                "rating": None,
                "url": url_item
            }
            products.append(product)

    except Exception as e:
        print("Ошибка при получении карточек:", e)

    driver.quit()
    print(f"Получено товаров: {len(products)}")
    return products




