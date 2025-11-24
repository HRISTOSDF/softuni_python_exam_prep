from project.aquarium.base_aquarium import BaseAquarium
from project.fish.base_fish import BaseFish
from project.fish.freshwater_fish import FreshwaterFish


class FreshwaterAquarium(BaseAquarium):
    INITIAL_CAPACITY = 50
    VALID_FISH_TYPE = FreshwaterFish

    def __init__(self, name: str):
        super().__init__(name, self.INITIAL_CAPACITY)

    def add_fish(self, fish: BaseFish):
        if not self.has_enough_capacity():
            return "Not enough capacity."
        if not isinstance(fish, self.VALID_FISH_TYPE):
            return "Water not suitable."
        self.fish.append(fish)
        return f"Successfully added {fish.__class__.__name__} to {self.name}."




