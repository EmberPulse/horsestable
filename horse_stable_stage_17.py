# === Stage 17: Слияние записей ===
# Project: HorseStable
def compare_horses(horse_a, horse_b):
    """
    Сравнивает две записи «лошадь» и объединяет их.
    Для каждого поля выбирается победитель по заранее заданным критериям.
    """
    criteria = {
        'кличка': lambda a, b: a > b,
        'возраст': lambda a, b: a > b,
        'порода': lambda a, b: a > b,
        'статус': lambda a, b: a > b,
    }

    merged = {}
    for field in criteria:
        winner = horse_a[field] if criteria[field](horse_a[field], horse_b[field]) else horse_b[field]
        merged[field] = winner

    return merged


if __name__ == '__main__':
    horse1 = {
        'кличка': 'Буянин',
        'возраст': 8,
        'порода': 'Ахалтекинская',
        'статус': 'Тренируется',
    }

    horse2 = {
        'кличка': 'Лиса',
        'возраст': 5,
        'порода': 'Тракторная',
        'статус': 'Отдыхает',
    }

    result = compare_horses(horse1, horse2)
    print('Объединённая запись:')
    for key, value in result.items():
        print(f'  {key}: {value}')
