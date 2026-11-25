# === Stage 10: Текстовый поиск ===
# Project: HorseStable
import re


class Horse:
    def __init__(self, name, age, breed, status):
        self.name = name
        self.age = age
        self.breed = breed
        self.status = status

    def to_line(self):
        return f"{self.name} | {self.age} лет | {self.breed} | {self.status}"


def highlight_match(text, query):
    query = query.strip().lower()
    if not query:
        return text
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    return pattern.sub(lambda m: f"\033[1;33m{m.group()}\033[0m", text)


def search_horses(horses, query):
    query = query.strip().lower()
    if not query:
        return [h for h in horses]
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    results = [h for h in horses if pattern.search(h.name)]
    return results


def find_and_display(horses, query):
    query = query.strip()
    if not query:
        print("Введите критерий поиска (напр. кличка лошади).")
        return
    matches = search_horses(horses, query)
    if not matches:
        print(f"Лошадей по запросу «{query}» не найдено.")
        return
    print(f"Найдено {len(matches)} лошадей по запросу «{query}»:")
    for horse in matches:
        line = horse.to_line()
        highlighted = highlight_match(line, query)
        print(highlighted)


if __name__ == "__main__":
    stable = [
        Horse("Булат", 6, "Ахалтекинская", "бодр"),
        Horse("Звезда", 4, "Англичанка", "здоров"),
        Horse("Стальной", 8, "Тхорн", "устал"),
        Horse("Красавица", 3, "Ахалтекинская", "бодр"),
    ]

    search_term = input("Поиск лошадей: ").strip()
    find_and_display(stable, search_term)
