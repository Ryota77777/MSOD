import requests
import json

def fetch_all_repos(username):
    all_repos = []
    page = 1

    while True:
        url = f"https://api.github.com/users/{username}/repos"
        params = {
            'per_page': 100,
            "page": page
        }

        print(f"Получаем страницу {page}...")

        response = requests.get(url, params=params)

        repos = response.json()

        if not repos:
            print("Конец списка!")
            break

        all_repos.extend(repos)
        page += 1

    return all_repos

username = "Ryota77777"

repos = fetch_all_repos(username)

#Сохранение в JSON
with open("repos.json", "w", encoding="utf-8") as f:
    json.dump(repos, f, ensure_ascii=False, indent=2)

#Вывод
print("/nНайдено репозиториев: ", len(repos))

print("/n=== Список названий ===")
for r in repos:
    print("-", r["name"])

print("\n=== Название + ссылка ===")
for r in repos:
    print(f"- {r["name"]}: {r['html_url']}")

