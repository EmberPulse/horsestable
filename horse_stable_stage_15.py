# === Stage 15: Быстрые фильтры ===
# Project: HorseStable
import datetime


def _parse_date(value):
    """Преобразует строку даты в объект datetime.date."""
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, str):
        try:
            return datetime.datetime.strptime(value.strip(), "%Y-%m-%d").date()
        except ValueError:
            return None
    return None


def is_today(record):
    """Проверяет, должна ли запись попасть в фильтр «сегодня»."""
    if not isinstance(record, dict) or "date" not in record:
        return False
    return _parse_date(record["date"]) == datetime.date.today()


def is_this_week(record, reference=None):
    """Проверяет, должна ли запись попасть в фильтр «на этой неделе»."""
    if not isinstance(record, dict) or "date" not in record:
        return False
    record_date = _parse_date(record["date"])
    if record_date is None:
        return False
    if reference is None:
        reference = datetime.date.today()
    start_of_week = reference - datetime.timedelta(days=reference.weekday())
    return start_of_week <= record_date <= reference


def is_overdue(record, due_date=None, reference=None):
    """Проверяет, является ли запись «просроченной»."""
    if not isinstance(record, dict):
        return False
    if "due_date" not in record and "due" not in record:
        return False
    record_date = _parse_date(record.get("due_date") or record.get("due"))
    if record_date is None:
        return False
    if due_date is not None:
        record_date = _parse_date(due_date)
        if record_date is None:
            return False
    if reference is None:
        reference = datetime.date.today()
    return record_date < reference


def filter_records(records, key="date", mode="today", reference=None):
    """Применяет выбранный быстрый фильтр к коллекция записей.

    Args:
        records: итерируемый объект с записями-словарями.
        key: ключ записи, по которому применяется фильтр.
        mode: один из «today», «this_week», «overdue».
        reference: опорная дата (по умолчанию текущая).

    Returns:
        список записей, прошедших выбранный фильтр.
    """
    if mode == "today":
        predicate = is_today
    elif mode == "this_week":
        predicate = lambda r: is_this_week(r, reference=reference)
    elif mode == "overdue":
        predicate = lambda r: is_overdue(r, reference=reference)
    else:
        raise ValueError("Неизвестный режим фильтра: {}".format(mode))
    return [record for record in records if predicate(record)]
