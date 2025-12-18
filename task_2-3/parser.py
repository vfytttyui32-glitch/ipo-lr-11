import requests
from bs4 import BeautifulSoup
import json

URL = "https://mgkct.minskedu.gov.by/%D0%BE-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%B4%D0%B6%D0%B5/%D0%BF%D0%B5%D0%B4%D0%B0%D0%B3%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%82%D0%B8%D0%B2"

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

teachers = []

# Нужно подобрать реальные селекторы под HTML сайта.
# Ниже пример: допустим, имя в <h3>, должность в <p>.
for i, block in enumerate(soup.select("div.teacher"), start=1):
    name = block.select_one("h3").get_text(strip=True)
    post = block.select_one("p").get_text(strip=True)
    teachers.append({"Teacher": name, "Post": post})
    print(f"{i}. Teacher: {name}; Post: {post};")

# Сохраняем в JSON
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(teachers, f, ensure_ascii=False, indent=4)
