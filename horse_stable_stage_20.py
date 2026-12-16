# === Stage 20: Смена статуса ===
# Project: HorseStable
from enum import Enum


class HorseStatus(str, Enum):
    """Возможные статусы лошади."""

    HEALTHY = "здоров"
    INJURED = "ранен"
    SICK = "болен"
    TRAINING = "на тренировке"
    RESTING = "на отдыхе"
    WORKING = "в работе"
    SELLING = "на продаже"
    DECEASED = "погибла"


class Horse:
    def __init__(self, name, age, breed, status=HorseStatus.HEALTHY, reason="новорожден"):
        self.name = name
        self.age = age
        self.breed = breed
        self.status = status
        self.reason = reason

    def change_status(self, new_status, reason=None):
        allowed = self._get_allowed_transitions()
        if new_status not in allowed:
            raise ValueError(
                f"Переход из статуса {self.status.value} в {new_status.value} "
                f"недопустим. Разрешённые: {', '.join(t.value for t in allowed)}"
            )
        self.status = new_status
        self.reason = reason or new_status.value

    def _get_allowed_transitions(self):
        current = self.status
        if current == HorseStatus.HEALTHY:
            return [HorseStatus.TRAINING, HorseStatus.RESTING, HorseStatus.WORKING,
                    HorseStatus.SELLING, HorseStatus.DECEASED]
        if current == HorseStatus.INJURED:
            return [HorseStatus.HEALTHY, HorseStatus.SELLING, HorseStatus.DECEASED]
        if current == HorseStatus.SICK:
            return [HorseStatus.HEALTHY, HorseStatus.RESTING, HorseStatus.DECEASED]
        if current == HorseStatus.TRAINING:
            return [HorseStatus.HEALTHY, HorseStatus.RESTING, HorseStatus.WORKING,
                    HorseStatus.SELLING, HorseStatus.DECEASED]
        if current == HorseStatus.RESTING:
            return [HorseStatus.HEALTHY, HorseStatus.TRAINING, HorseStatus.WORKING,
                    HorseStatus.SELLING, HorseStatus.DECEASED]
        if current == HorseStatus.WORKING:
            return [HorseStatus.HEALTHY, HorseStatus.TRAINING, HorseStatus.RESTING,
                    HorseStatus.INJURED, HorseStatus.SELLING, HorseStatus.DECEASED]
        if current == HorseStatus.SELLING:
            return [HorseStatus.DECEASED]
        if current == HorseStatus.DECEASED:
            return []
        return []
