from project.astronaut.astronaut_repository import AstronautRepository
from project.astronaut.biologist import Biologist
from project.astronaut.geodesist import Geodesist
from project.astronaut.meteorologist import Meteorologist
from project.planet.planet import Planet
from project.planet.planet_repository import PlanetRepository


class SpaceStation:
    OXYGEN_AMOUNT = 10
    VALID_ASTRONAUT_TYPE = {"Biologist":Biologist,
                            "Geodesist": Geodesist,
                            "Meteorologist": Meteorologist}


    def __init__(self):
        self.planet_repository = PlanetRepository()
        self.astronaut_repository= AstronautRepository()
        self.number_of_successful_missions = 0
        self.number_of_incompleted_missions = 0


    def add_astronaut(self,astronaut_type: str, name: str):
        if astronaut_type not in self.VALID_ASTRONAUT_TYPE:
            raise Exception("Astronaut type is not valid!")
        if self.astronaut_repository.find_by_name(name) is not None:
            return f"{name} is already added."
        new_astronaut = self.VALID_ASTRONAUT_TYPE[astronaut_type](name)
        self.astronaut_repository.add(new_astronaut)
        return f"Successfully added {astronaut_type}: {name}."

    def add_planet(self,name: str, items: str):
        if self.planet_repository.find_by_name(name) is not None:
            return f"{name} is already added."
        new_planet = Planet(name)
        new_planet.add_items(items)
        self.planet_repository.add(new_planet)
        return f"Successfully added Planet: {name}."

    def retire_astronaut(self, name: str):
        current_astronaut = self.astronaut_repository.find_by_name(name)
        if current_astronaut is None:
            raise Exception(f"Astronaut {name} doesn't exist!")
        self.astronaut_repository.remove(current_astronaut)
        return f"Astronaut {name} was retired!"

    def recharge_oxygen(self):
        for astronaut in self.astronaut_repository.astronauts:
            astronaut.increase_oxygen(self.OXYGEN_AMOUNT)


    def send_on_mission(self,planet_name: str):
        planet = self.planet_repository.find_by_name(planet_name)
        if planet is None:
            raise Exception("Invalid planet name!")
        suitable_astronauts = self.astronaut_repository.get_suitable_astronauts()
        if not suitable_astronauts:
            raise Exception("You need at least one astronaut to explore the planet!")

        astronauts_on_mission = suitable_astronauts[:5]
        astronauts_been_on_a_planet = []

        for astronaut in astronauts_on_mission:
            astronauts_been_on_a_planet.append(astronaut)
            while astronaut.oxygen > 0 and planet.items:
                item_collected = planet.items.pop()
                astronaut.backpack.append(item_collected)
                astronaut.breathe()
            if not planet.items:
                self.number_of_successful_missions += 1
                return (f"Planet: {planet_name} was explored. {len(astronauts_been_on_a_planet)} astronauts "
                        f"participated in collecting items.")
        self.number_of_incompleted_missions += 1
        return "Mission is not completed."


    def report(self):
        result = [f"{self.number_of_successful_missions} successful missions!",
                  f"{self.number_of_incompleted_missions} missions were not completed!","Astronauts' info:"]

        for astronaut in self.astronaut_repository.astronauts:
            result.append(f"Name: {astronaut.name}")
            result.append(f"Oxygen: {astronaut.oxygen}")
            backpack_items = ", ".join(astronaut.backpack) if astronaut.backpack else 'none'
            result.append(f"Backpack items: {backpack_items}")

        return "\n".join(result)


























