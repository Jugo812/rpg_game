from __future__ import annotations
from abc import ABC, abstractmethod
from core.exceptions import (LoseExceprion, InvalidTargetException, InvalidHealException)
import random


class Character(ABC):
    def __init__(self, hp: float, max_hp: float, mana: int):
        self._hp = hp
        self._hp_max = max_hp
        self._mana = mana

    def take_damage(self, amount_of_damage: float):
        self._hp -= amount_of_damage
    
    def heal(self, amount: float):
        self._hp = self._hp + amount if self._hp + amount < self._hp_max else self._hp_max

    @abstractmethod
    def attack(self, target: Character):
        pass
    
class Monster(Character, ABC):
    def __init__(self, hp: float, max_hp: float, mana: int):
        super().__init__(hp, max_hp, mana)
        self._is_active = True
    
    def take_damage(self, amount_of_damage: float):
        if self._is_active:
            super().take_damage(amount_of_damage)
        else:
            raise InvalidTargetException("Цель мертва")
    
    def heal(self, amount: float):
        if self._is_active:
            super().heal(amount)
        else:
            raise InvalidHealException()

class Hero(Character, ABC):
    def take_damage(self, amount_of_damage: float):
        super().take_damage(amount_of_damage)
        if self._hp <= 0:
         raise LoseException("Вы погибли")

class Warrior(Hero):
    def __init__(self, name: str) -> None:
        self._name = name
        self._hp = 120
        self._max_hp = 120
        self._rage = 0

    def attack(self, target: Character) -> int:
        damage = random.randint(10, 15)
        self.rage = min(self.rage + 10, 100)
        target.take_damage(damage)
        return damage

    def heavy_blow(self, target) -> int:
        if self.rage < 30:
            raise ValueError("не хватает ярости")
        damage = random.randint(25, 35) + self.rage
        self.rage = 0
        target.take_damage(damage)
        return damage

    def is_alive(self) -> bool:
        return self.hp > 0

