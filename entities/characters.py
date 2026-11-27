from __future__ import annotations
from abc import ABC, abstractmethod
from core.exceptions import (LoseExceprion, InvalidTargetException, InvalidHealException, AbilityOnCooldownException, NegativeValueError)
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

class Tank(Hero):
    def __init__(self, name: str) -> None:
        super().__init__(name, hp=200, armor=)
    def attack(self, target: Character):
        damage = random.randint(6, 10)
        target.take_damage(damage)
        return damage

    def shield_wall(self):
        self._guard = random.randint(20, 30)
        return self._guard

    def take_damage(self, amount: int):
        if getattr(self, "_guard", 0) > 0:
            absorbed = min(self._guard, amount)
            self._guard -= absorbed
            amount -= absorbed
        return super().take_damage(amount)

    def taunt(self, target):
        target._armor = max(target._armor - target._armor // 5, 0)

    def special(self, target: Character):
        return self.shield_wall()

class Assassin(Hero):
    def __init__(self, name: str):
        super().__init__(name, hp=90, armor=)
        self._charges = 0
        self._poison = {}

    def attack(self, target: Character) -> int:
        self._charges = min(self._charges + 1, 3)
        crit_chance = 0.1 + 0.15 * self._charges
        damage = random.randint(14, 18)
        if random.random() < crit_chance:
            damage *= 2
        target.take_damage(damage)
        return damage

    def backstab(self, target: Character):
        if self._charges == 0:
            raise ValueError("нет зарядов — сначала атакуйте обычным способом")
        damage = self._charges * random.randint(18, 24)
        self._charges = 0
        target.take_damage(damage)
        self._poison[id(target)] = 3
        return damage

    def vanish(self) -> None:
        self._stealth = True

    def take_damage(self, amount: int):
        if getattr(self, "_stealth", False):
            self._stealth = False
            return 0
        return super().take_damage(amount)

    def tick_poison(self, target: Character):
        key = id(target)
        if self._poison.get(key, 0) > 0:
            target.take_damage(7)
            self._poison[key] -= 1
            return 7
        return 0

    def special(self, target: Character):
        return self.backstab(target)

class Wizard(Hero, ABC):
    def spend_mana(self, cost: int):
        if cost < 0:
            raise NegativeValueError
        if self._current_mana < cost:
            raise NotEnoughManaError
        self._current_mana -= cost    
