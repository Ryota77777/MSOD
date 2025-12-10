from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["jobs_db"]
collection = db["vacancies"]

test_data = [
    {"title": "Python Developer", "company": "Google", "salary_min": 150000, "salary_max": 250000},
    {"title": "Backend Engineer", "company": "Yandex", "salary_min": 120000, "salary_max": 180000},
    {"title": "Junior Python Dev", "company": "Old Startup", "salary_min": 40000, "salary_max": 60000},
    {"title": "Data Scientist", "company": "Sber", "salary_min": 180000, "salary_max": 300000},
    {"title": "QA Engineer", "company": "VK", "salary_min": 90000, "salary_max": 120000},
]

collection.insert_many(test_data)
print("Тестовые данные добавлены!")
