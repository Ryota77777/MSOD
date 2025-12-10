from pymongo import MongoClient

def find_vacancies_with_salary(min_salary):
    client = MongoClient("mongodb://localhost:27017/")
    db = client["jobs_db"]
    collection = db["vacancies"]

    query = {
        "$or": [
            {"salary_min": {"$gte": min_salary}},
            {"salary_max": {"$gte": min_salary}}
        ]
    }

    results = collection.find(query)

    print(f"\nВакансии с зарплатой выше {min_salary}:\n")
    for vac in results:
        print(f"{vac['title']} | {vac['company']} | {vac['salary_min']}–{vac['salary_max']}")


find_vacancies_with_salary(100000)

