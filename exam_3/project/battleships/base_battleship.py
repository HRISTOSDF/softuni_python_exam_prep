import re
from abc import ABC, abstractmethod


class BaseBattleship(ABC):
    def __init__(self, name: str, health: int, hit_strength: int, ammunition: int):
        self.name = name
        self.health = health
        self.hit_strength = hit_strength
        self.ammunition = ammunition
        self.is_attacking: bool = False
        self.is_available: bool = True




    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        pattern = r"^[A-Za-z]+$"
        if not re.fullmatch(pattern, value):
            raise ValueError("Ship name must contain only letters!")
        self.__name = value


    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, value):
        self.__health = max(0, value)


    def take_damage(self, enemy_battleship: "BaseBattleship")-> None:
        self.health -= enemy_battleship.hit_strength



    @abstractmethod
    def attack(self):
        pass










