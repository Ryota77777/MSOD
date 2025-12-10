from pymongo import MongoClient

# подключение к локальной MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["jobs_db"]          # база
collection = db["vacancies"]    # коллекция


def add_unique_vacancy(vacancy: dict):
    """
    Добавляет вакансию только если её нет в базе (по уникальному url)
    """

    # Проверяем, есть ли такая вакансия в базе
    exists = collection.find_one({"url": vacancy["url"]})

    if exists:
        print(f"Вакансия уже есть в базе: {vacancy['title']}")
        return False

    # Если нет — вставляем
    collection.insert_one(vacancy)
    print(f"Добавлена новая вакансия: {vacancy['title']}")
    return True


test_vacancies = [
    {
        "title": "Python Developer",
        "company": "Google",
        "url": "https://jobs.google.com/python-dev"
    },
    {
        "title": "Backend Engineer",
        "company": "Meta",
        "url": "https://meta.com/jobs/123"
    },
    {
        # дубликат — второй раз не добавится
        "title": "Python Developer",
        "company": "Google",
        "url": "https://jobs.google.com/python-dev"
    }
]

for v in test_vacancies:
    add_unique_vacancy(v)
