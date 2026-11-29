# === Stage 12: Теги ===
# Project: HorseStable
from typing import List, Dict, Optional


class HorseTag:
    """Отдельный тег, привязанный к лошади."""

    def __init__(self, tag: str, description: str = ""):
        self.tag = tag
        self.description = description

    def __repr__(self):
        return f"HorseTag(tag={self.tag!r}, description={self.description!r})"


class Horse:
    def __init__(self, name: str, age: int, breed: str, status: str = "healthy"):
        self.name = name
        self.age = age
        self.breed = breed
        self.status = status
        self.tags: List[HorseTag] = []

    def add_tag(self, tag: str, description: str = "") -> bool:
        """Добавить тег. Возвращает False, если тег уже есть."""
        if self._find_tag(tag):
            return False
        self.tags.append(HorseTag(tag, description))
        return True

    def remove_tag(self, tag: str) -> bool:
        """Удалить тег по значению. Возвращает True, если что-то удалено."""
        index = self._find_tag(tag)
        if index is None:
            return False
        del self.tags[index]
        return True

    def _find_tag(self, tag: str) -> Optional[int]:
        for i, t in enumerate(self.tags):
            if t.tag == tag:
                return i
        return None

    def find_tags(self, tag: str) -> List[HorseTag]:
        """Вернуть все теги, совпадающие с подстрокой (регистронезависимо)."""
        lowered = tag.lower()
        return [t for t in self.tags if lowered in t.tag.lower()]

    def find_tag_by_name(self, tag: str) -> Optional[HorseTag]:
        """Вернуть первый точный тег по значению или None."""
        return self._find_tag(tag)
