from fileinput import filename

import requests
import json


url_api_hh = "https://api.hh.ru/vacancies"

def fetch_hh_vacancies(url: str, page: int = 0):
    query_params = {
        "text": "django OR fastapi OR aiohttp OR litestar OR flask",
        "per_page": 100,
        "page": page,

    }
    resp = requests.get(url=url, params=query_params)
    if resp.status_code != 200:
        print("Запрос упал с ошибкой", resp.text)
    print(f"Загрузка, Страницa: {page}")
    result = resp.json()
    return result

def fetch_all_hh_vacancies(url: str):
    page = 0
    vacancies_data = []
    while True:
        if page > 19:
            break
        vacancies = fetch_hh_vacancies(url=url, page=page)
        if not len(vacancies["items"]):
            break
        page = page + 1
        vacancies_data.extend(vacancies["items"])

    with open(file="vacancies.json", mode="w", encoding="utf-8") as file:
        file.write(json.dumps(obj=vacancies_data, ensure_ascii=False))


def main():
    fetch_all_hh_vacancies(url=url_api_hh)


if __name__ == "__main__":
    main()