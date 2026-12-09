# === Stage 16: Поиск дубликатов ===
# Project: HorseStable
def normalize_horse(horse: dict) -> tuple:
    """Нормализуем поля лошади к сопоставимому виду.

    Приводим кличку к нижнему регистру, убираем лишние пробелы,
    приводим возраст к числу, породу к нижнему регистру.
    """
    name = (horse.get("кличка") or "").strip().lower()
    age = horse.get("возраст")
    age = int(age) if isinstance(age, str) and age.strip() else age
    breed = (horse.get("порода") or "").strip().lower()
    return (name, age, breed)


def horses_equal(horse_a: dict, horse_b: dict) -> bool:
    """Сравниваем двух лошадей по нормализованным полям."""
    return normalize_horse(horse_a) == normalize_horse(horse_b)


def find_duplicate_horses(horses: list) -> list:
    """Находим дубликаты среди списка лошадей.

    Проходим по парам и собираем индексы пар, где лошади совпадают
    по нормализованным кличке, возрасту и породе. Дубликаты с
    одинаковыми кличками, но отличающимися по другим полям не считаем.
    """
    duplicates = []
    for i in range(len(horses)):
        for j in range(i + 1, len(horses)):
            if horses_equal(horses[i], horses[j]):
                duplicates.append((i, j))
    return duplicates


def remove_duplicate_horses(horses: list) -> list:
    """Убираем дубликаты, оставляя первую вхождение по кличке.

    Для каждой клички оставляем только первую лошадь, остальные
    с такой же кличкой считаем дубликатами и убираем.
    """
    seen = {}
    result = []
    for horse in horses:
        key = horse.get("кличка")
        if key is not None:
            key = key.strip().lower()
            if key in seen:
                continue
            seen[key] = len(result)
        result.append(horse)
    return result
