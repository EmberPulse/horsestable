# === Stage 19: Статусы записей ===
# Project: HorseStable
"""
Этап 19: жизненные статусы лошади и допустимые переходы между ними.

Модуль самодостаточный: стандартная библиотека, без внешних ссылок.
Определяет набор статусов и карту переходов, применяемых при смене статуса.
"""

__all__ = [
    "LIFE_STATUS",
    "TRANSITIONS",
    "valid_transitions",
    "apply_transition",
    "is_valid_transition",
    "resolve_status",
]


LIFE_STATUS = (
    "foal",        # жеребёнок
    "yearling",    # годовалый
    "colt",        # жеребец
    "mare",        # кобыла
    "retired",     # отслуживший (вывод на покой)
    "healthy",     # здоровая рабочая лошадь
    "injured",     # раненая
    "deceased",    # умершая
)

# Ключи таблицы — статусы, из которых возможен переход.
_TRANSITION_KEYS = (
    "foal",
    "yearling",
    "colt",
    "mare",
    "healthy",
    "injured",
    "retired",
)

# Каркас: для каждого статуса — список допустимых целевых статусов.
_TRANSITIONS = {
    "foal": ("yearling", "injured"),
    "yearling": ("colt", "mare", "injured"),
    "colt": ("mare", "healthy", "retired", "injured"),
    "mare": ("healthy", "retired", "injured"),
    "healthy": ("injured", "retired"),
    "injured": ("healthy", "retired", "deceased"),
    "retired": ("deceased"),
}


def valid_transitions(status):
    """Возвращает список допустимых целевых статусов для данного статуса."""
    return list(_TRANSITIONS.get(status, ()))


def is_valid_transition(status, target):
    """Проверка, что переход из status в target разрешён."""
    return target in valid_transitions(status)


def apply_transition(current, target):
    """
    Возвращает новый статус после применения перехода.

    Если переход невозможен или уже применяется (current == target),
    возвращается текущий статус без изменений.
    """
    if not is_valid_transition(current, target):
        return current
    return target


def resolve_status(lifecycle):
    """
    Расшифровывает числовой этап жизненного цикла в статус.

    lifecycle — целое число от 0 до 6, соответствующее индексу в LIFE_STATUS.
    Для значений вне диапазона возвращается статус "foal".
    """
    if not isinstance(lifecycle, int):
        return "foal"
    if 0 <= lifecycle < len(LIFE_STATUS):
        return LIFE_STATUS[lifecycle]
    return "foal"


def transition_table():
    """Возвращает строковую таблицу допустимых переходов для документации."""
    lines = []
    for source in _TRANSITION_KEYS:
        targets = valid_transitions(source)
        arrow = "->" if targets else "X"
        lines.append(f"  {source} {arrow} {', '.join(targets) if targets else 'нет переходов'}")
    return "\n".join(lines)
