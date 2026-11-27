# === Stage 11: Поиск по нескольким словам ===
# Project: HorseStable
def search_horses(horses, terms):
    """Поиск лошадей по нескольким словам с поддержкой исключений через префикс '-'.

    Каждый термин должен встречаться в лошади (в кличке, породе или статусе).
    Термин с префиксом '-' исключает лошадей, где встречается соответствующее слово.
    Сравнение нечувствительно к регистру. Поиск выполняется по отдельным словам.
    """
    terms = [term.strip() for term in terms if term.strip()]
    if not terms:
        return []

    negated = set()
    required = set()
    for term in terms:
        if term.startswith("-"):
            negated.add(term[1:].lower())
        else:
            required.add(term.lower())

    def field_values(horse):
        return {
            horse["имя"].lower(),
            horse["порода"].lower(),
            horse["статус"].lower(),
        }

    results = []
    for horse in horses:
        values = field_values(horse)
        if not required.issubset(values):
            continue
        if negated & values:
            continue
        results.append(horse)
    return results


def search_horses_cli(horses, terms):
    """Удобная обёртка для командной строки: принимает строку запроса."""
    tokens = []
    current = ""
    for char in terms:
        if char.isspace():
            if current:
                tokens.append(current)
                current = ""
        else:
            current += char
    if current:
        tokens.append(current)
    return search_horses(horses, tokens)


if __name__ == "__main__":
    sample = [
        {"имя": "Бурый", "возраст": 5, "порода": "Ахалтекинская", "статус": "Тренируется"},
        {"имя": "Грэй", "возраст": 7, "порода": "Английская", "статус": "Ветеринар"},
        {"имя": "Рыжик", "возраст": 3, "порода": "Трактовая", "статус": "Отдых"},
        {"имя": "Чёрный", "возраст": 6, "порода": "Ахалтекинская", "статус": "Тренируется"},
    ]
    print(search_horses(sample, ["ахалтеки", "трениру"]))
    print(search_horses(sample, ["ахалтеки", "-трениру"]))
    print(search_horses_cli(sample, "ахалтеки -отдых"))
