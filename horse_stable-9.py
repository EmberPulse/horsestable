# === Stage 9: Сортировка записей ===
# Project: HorseStable
def sort_horses_by_name(horses, reverse=False):
    return sorted(horses, key=lambda horse: horse["кличка"], reverse=reverse)


def sort_horses_by_creation_date(horses, reverse=False):
    return sorted(horses, key=lambda horse: horse["дата_создания"], reverse=reverse)


def sort_horses(horses, field=None, reverse=False):
    if field is None:
        return horses
    if field == "кличка":
        return sort_horses_by_name(horses, reverse=reverse)
    if field == "дата_создания":
        return sort_horses_by_creation_date(horses, reverse=reverse)
    raise ValueError("Неподдерживаемое поле для сортировки")


def get_creation_date(horse):
    return horse.get("дата_создания", horse.get("_id"))


def create_horse(cличка, порода, возраст, дата_создания):
    horse = {
        "кличка": кличка,
        "возраст": возраст,
        "порода": порода,
        "статус": "на содержании",
        "дата_создания": дата_создания,
    }
    return horse


def sort_creation_dates(horses, reverse=False):
    return sorted(horses, key=lambda horse: get_creation_date(horse), reverse=reverse)
