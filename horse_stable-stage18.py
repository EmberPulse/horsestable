# === Stage 18: Избранное ===
# Project: HorseStable
from typing import List, Optional


class Horse:
    def __init__(self, name: str, age: int, breed: str,
                 status: str = "healthy"):
        self.name = name
        self.age = age
        self.breed = breed
        self.status = status
        self.is_favorite: bool = False

    def set_favorite(self, value: bool) -> None:
        self.is_favorite = bool(value)

    def toggle_favorite(self) -> None:
        self.is_favorite = not self.is_favorite

    def is_favorited(self) -> bool:
        return self.is_favorite


class HorseStable:
    def __init__(self):
        self.horses: List[Horse] = []

    def add_horse(self, name: str, age: int, breed: str,
                  status: str = "healthy") -> Horse:
        horse = Horse(name, age, breed, status)
        self.horses.append(horse)
        return horse

    def get_favorite_horses(self) -> List[Horse]:
        return [horse for horse in self.horses if horse.is_favorite]

    def make_favorite(self, horse: Horse) -> None:
        if horse in self.horses:
            horse.set_favorite(True)

    def remove_favorite(self, horse: Horse) -> None:
        if horse in self.horses:
            horse.set_favorite(False)

    def toggle_favorite(self, horse: Horse) -> None:
        if horse in self.horses:
            horse.toggle_favorite()
