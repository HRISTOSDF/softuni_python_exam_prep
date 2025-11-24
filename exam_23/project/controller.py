from project.aquarium.base_aquarium import BaseAquarium
from project.aquarium.freshwater_aquarium import FreshwaterAquarium
from project.aquarium.saltwater_aquarium import SaltwaterAquarium
from project.decoration.decoration_repository import DecorationRepository
from project.decoration.ornament import Ornament
from project.decoration.plant import Plant
from project.fish.freshwater_fish import FreshwaterFish
from project.fish.saltwater_fish import SaltwaterFish


class Controller:
    VALID_AQUARIUM_TYPES = {"FreshwaterAquarium": FreshwaterAquarium,
                            "SaltwaterAquarium": SaltwaterAquarium}

    VALID_DECORATION_TYPES = {"Ornament": Ornament,
                            "Plant": Plant}

    VALID_FISH_TYPES = {"FreshwaterFish": FreshwaterFish,
                        "SaltwaterFish":SaltwaterFish}

    def __init__(self):
        self.decorations_repository = DecorationRepository()
        self.aquariums: list[BaseAquarium] = []

    def add_aquarium(self, aquarium_type: str, aquarium_name: str):
        if aquarium_type not in self.VALID_AQUARIUM_TYPES:
            return "Invalid aquarium type."
        new_aquarium = self.VALID_AQUARIUM_TYPES[aquarium_type](aquarium_name)
        self.aquariums.append(new_aquarium)
        return f"Successfully added {aquarium_type}."


    def add_decoration(self,decoration_type: str):
        if decoration_type not in self.VALID_DECORATION_TYPES:
            return "Invalid decoration type."
        new_decoration = self.VALID_DECORATION_TYPES[decoration_type]()
        self.decorations_repository.add(new_decoration)
        return f"Successfully added {decoration_type}."


    def insert_decoration(self,aquarium_name: str, decoration_type: str):
        current_deco = self.decorations_repository.find_by_type(decoration_type)
        current_aquarium = self._find_aquarium_by_name(aquarium_name)
        if current_deco ==  "None":
            return f"There isn't a decoration of type {decoration_type}."
        current_aquarium.add_decoration(current_deco)
        self.decorations_repository.remove(current_deco)
        return f"Successfully added {decoration_type} to {aquarium_name}."

    def add_fish(self,aquarium_name: str, fish_type: str, fish_name: str, fish_species: str, price: float):
        aquarium = self._find_aquarium_by_name(aquarium_name)
        if fish_type not in self.VALID_FISH_TYPES:
            return f"There isn't a fish of type {fish_type}."
        new_fish = self.VALID_FISH_TYPES[fish_type](fish_name, fish_species, price)
        result =  aquarium.add_fish(new_fish)
        return result


    def feed_fish(self, aquarium_name: str):
        aquarium = self._find_aquarium_by_name(aquarium_name)
        aquarium.feed()
        return f"Fish fed: {aquarium.fish_count}"


    def calculate_value(self,aquarium_name: str):
        aquarium = self._find_aquarium_by_name(aquarium_name)
        value = aquarium.total_aquarium_price
        return f"The value of Aquarium {aquarium_name} is {value:.2f}."


    def report(self):
        result = []
        for aquarium in self.aquariums:
            result.append(str(aquarium))
        return "\n".join(result)

    #Helper methods
    def _find_aquarium_by_name(self, name):
        return next((a for a in self.aquariums if a.name == name),None)
























