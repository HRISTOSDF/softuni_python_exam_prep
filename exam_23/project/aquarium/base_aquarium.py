from abc import ABC,abstractmethod

from project.decoration.base_decoration import BaseDecoration
from project.fish.base_fish import BaseFish


class BaseAquarium(ABC):
    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.decorations: list[BaseDecoration] = []
        self.fish: list[BaseFish] = []


    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Aquarium name cannot be an empty string.")
        self.__name = value

    @property
    def total_fish_price(self):
        return sum(fish.price for fish in self.fish)

    @property
    def total_deco_price(self):
        return sum(deco.price for deco in self.decorations)

    @property
    def total_aquarium_price(self):
        return self.total_fish_price + self.total_deco_price

    @property
    def fish_count(self):
        return len(self.fish)

    @property
    def decoration_count(self):
        return len(self.decorations)

    @property
    def fish_names(self):
        return [fish.name for fish in self.fish]

    def calculate_comfort(self):
        return sum(deco.comfort for deco in self.decorations)


    @abstractmethod
    def add_fish(self, fish):
        pass

    def add_decoration(self, decoration):
        self.decorations.append(decoration)



    def remove_fish(self,fish):
        if fish in self.fish:
            self.fish.remove(fish)


    def feed(self):
        for fish in self.fish:
            fish.eat()

    def has_enough_capacity(self):
        return self.capacity > len(self.fish)

    def __str__(self):
        result = [f"{self.name}:"]
        fish_names = ' '.join(self.fish_names)
        if not fish_names:
            result.append("Fish: none")
        else:
            result.append(f"Fish: {fish_names}")
        result.append(f"Decorations: {self.decoration_count}")
        result.append(f"Comfort: {self.calculate_comfort()}")

        return "\n".join(result)


























