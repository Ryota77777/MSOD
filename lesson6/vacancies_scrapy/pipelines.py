import sqlite3

DB_NAME = "vacancies.db"

class SQLitePipeline:
    def open_spider(self, spider):
        self.conn = sqlite3.connect(DB_NAME)
        self.cur = self.conn.cursor()
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS vacancies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                salary_min INTEGER,
                salary_max INTEGER,
                currency TEXT,
                link TEXT UNIQUE,
                source TEXT
            )
        """)
        self.conn.commit()

    def close_spider(self, spider):
        self.conn.commit()
        self.conn.close()

    def process_item(self, item, spider):
        try:
            self.cur.execute("""
                INSERT INTO vacancies (title, salary_min, salary_max, currency, link, source)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                item.get("title"),
                item.get("salary_min"),
                item.get("salary_max"),
                item.get("currency"),
                item.get("link"),
                item.get("source")
            ))
            print(f"Добавлено: {item.get('title')}")
        except sqlite3.IntegrityError:
            print(f"Уже есть в базе: {item.get('title')}")
        return item
