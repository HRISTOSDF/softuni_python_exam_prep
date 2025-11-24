from project.astronaut.astronaut import Astronaut


class AstronautRepository:
    MIN_OXYGEN_REQUIREMENT_FOR_MISSION = 30

    def __init__(self,):
        self.astronauts: list[Astronaut] = []


    def add(self,astronaut: Astronaut):
        self.astronauts.append(astronaut)

    def remove(self,astronaut: Astronaut):
        self.astronauts.remove(astronaut)

    def find_by_name(self,name: str):
        return next((astronaut for astronaut in self.astronauts if astronaut.name == name),None)

    def sort_astronauts_by_oxygen(self):
        return sorted(self.astronauts, key= lambda o: -o.oxygen)

    def get_suitable_astronauts(self):
        return [astronaut for astronaut in self.sort_astronauts_by_oxygen() if astronaut.oxygen > self.MIN_OXYGEN_REQUIREMENT_FOR_MISSION]