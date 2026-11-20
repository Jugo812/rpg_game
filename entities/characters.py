from __future__ import annotations
from abc import ABC, abstractmethod
from core.exceptions import 
import random

class Character(ABC):
    def __init__(self, hp: float, max_hp: float, mana: int):
        self._hp = hp
        self._hp_max = _hp_max
        self._mana = mana

    def take_damage(self, amount_of_damage: float):
        self._hp -= amount_of_damage
    
    def heal(self, amount: float):
        self._hp = self._hp + amount if self._hp + amount < self._hp_max else self._hp_max

class Warrior(Character):
    def __init__(self, name: str) -> None:
        self.name = name
        self.hp = 120
        self.max_hp = 120
        self.rage = 0

    def attack(self, target) -> int:
        damage = random.randint(10, 15)
        self.rage = min(self.rage + 10, 100)
        target.hp -= damage
        return damage

    def heavy_blow(self, target) -> int:
        if self.rage < 30:
            raise ValueError("не хватает ярости")
        damage = random.randint(25, 35) + self.rage
        self.rage = 0
        target.hp -= damage
        return damage

    def is_alive(self) -> bool:
        return self.hp > 0

