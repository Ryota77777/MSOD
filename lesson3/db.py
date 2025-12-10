import sqlite3

DB_PATH = "news.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT,
                title TEXT,
                link TEXT UNIQUE,
                pub_date TEXT        
            )
        """)

def save_news(news_list):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.cursor()
        for item in news_list:
            try:
                cur.execute("""
                    INSERT INTO news (source, title, link, pub_date)
                    VALUES (?,?,?,?)
                    """, (item["source"], item["title"], item["link"], item["pub_date"]))
            except sqlite3.IntegrityError:
                continue
                

