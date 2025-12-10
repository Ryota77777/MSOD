import sqlite3

DB_NAME = "mvideo.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS trending (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            productId INTEGER UNIQUE,
            name TEXT,
            price REAL,
            category TEXT,
            rating REAL,
            url TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_product(product):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    try:
        cur.execute("""
            INSERT INTO trending (productId, name, price, category, rating, url)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            product["productId"],
            product["name"],
            float(product["price"]) if product["price"] else None,
            product["category"],
            product["rating"],
            product["url"]
        ))
        print(f"Добавлен: {product['name']}")
    except sqlite3.IntegrityError:
        print(f"Уже существует: {product['name']}")

    conn.commit()
    conn.close()
