# === Stage 13: Группировка ===
# Project: HorseStable
from collections import Counter


def group_horses_by_age(horses):
    age_counter = Counter(horse['age'] for horse in horses)
    return dict(sorted(age_counter.items()))


def count_in_age_group(horses, age):
    return sum(1 for horse in horses if horse['age'] == age)


if __name__ == '__main__':
    sample_horses = [
        {'name': 'Штурм', 'age': 5, 'breed': 'Ахалтекинская', 'status': 'тренируется'},
        {'name': 'Ласточка', 'age': 3, 'breed': 'Тёмная', 'status': 'отдыхает'},
        {'name': 'Гром', 'age': 5, 'breed': 'Ахалтекинская', 'status': 'на тренировке'},
        {'name': 'Снегирь', 'age': 7, 'breed': 'Липицанская', 'status': 'на отдыхе'},
        {'name': 'Вихрь', 'age': 3, 'breed': 'Тёмная', 'status': 'в работе'},
    ]

    print('Группировка лошадей по возрасту:', group_horses_by_age(sample_horses))
    print('Количество в группе 5 лет:', count_in_age_group(sample_horses, 5))
