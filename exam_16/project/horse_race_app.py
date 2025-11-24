from project.horse_race import HorseRace
from project.horse_specification.appaloosa import Appaloosa
from project.horse_specification.horse import Horse
from project.horse_specification.thoroughbred import Thoroughbred
from project.jockey import Jockey


class HorseRaceApp:
    VALID_HORSE_TYPES = {"Appaloosa":Appaloosa,
                         "Thoroughbred":Thoroughbred}


    def __init__(self):
        self.horses: list[Horse] = []
        self.jockeys: list[Jockey] = []
        self.horse_races: list[HorseRace] = []

    def add_horse(self, horse_type: str, horse_name: str, horse_speed: int):
        if self._search_horse_in_collection(horse_name) is not None:
            raise Exception(f"Horse {horse_name} has been already added!")
        if horse_type in self.VALID_HORSE_TYPES:
            new_horse = self._create_horse(horse_type, horse_name, horse_speed)
            self.horses.append(new_horse)
            return f"{horse_type} horse {horse_name} is added."


    def add_jockey(self,jockey_name: str, age: int):
        if self._search_jockey_in_collection(self.jockeys, jockey_name) is not None:
            raise Exception(f"Jockey {jockey_name} has been already added!")
        new_jockey = self._create_jockey(jockey_name, age)
        self.jockeys.append(new_jockey)
        return f"Jockey {jockey_name} is added."

    def create_horse_race(self, race_type: str):
        if self._search_race_in_collection(race_type) is not None:
            raise Exception(f"Race {race_type} has been already created!")
        new_race = HorseRace.create(race_type)
        self.horse_races.append(new_race)
        return f"Race {race_type} is created."


    def add_horse_to_jockey(self, jockey_name: str, horse_type: str):
        current_jockey = self._search_jockey_in_collection(self.jockeys,jockey_name)
        current_horse = next((horse for horse in reversed(self.horses) if horse.__class__.__name__ == horse_type and not horse.is_taken),None)
        if current_jockey is None:
            raise Exception(f"Jockey {jockey_name} could not be found!")
        if current_horse is None:
            raise Exception(f"Horse breed {horse_type} could not be found!")
        if current_jockey.has_a_horse:
            return f"Jockey {jockey_name} already has a horse."
        current_jockey.horse = current_horse
        current_horse.change_horse_status()
        return f"Jockey {jockey_name} will ride the horse {current_horse.name}."

    def add_jockey_to_horse_race(self,race_type: str, jockey_name: str):
        horse_race = self._search_race_in_collection(race_type)
        if horse_race is None:
            raise Exception(f"Race {race_type} could not be found!")
        current_jockey = self._search_jockey_in_collection(self.jockeys, jockey_name)
        if current_jockey is None:
            raise Exception(f"Jockey {jockey_name} could not be found!")
        if not current_jockey.has_a_horse:
            raise Exception(f"Jockey {jockey_name} cannot race without a horse!")
        if horse_race.jockey_in_race_list(current_jockey.name):
            return f"Jockey {jockey_name} has been already added to the {race_type} race."
        horse_race.add_jockey(current_jockey)
        return f"Jockey {jockey_name} added to the {race_type} race."

    def start_horse_race(self, race_type: str):
        current_race = self._search_race_in_collection(race_type)
        if current_race is None:
            raise Exception(f"Race {race_type} could not be found!")
        if not current_race.can_start_the_race:
            raise Exception(f"Horse race {race_type} needs at least two participants!")
        winner: Jockey = current_race.fastest_horse
        return f"The winner of the {race_type} race, with a speed of {winner.horse.speed}km/h is {winner.name}! Winner's horse: {winner.horse.name}."








    #Helper Methods

    def _search_race_in_collection(self, race_type)-> HorseRace:
        return next((race for race in self.horse_races if race.race_type == race_type),None)

    @staticmethod
    def _search_jockey_in_collection(collection: list[Jockey] , jockey_name)-> Jockey | None:
        return next((jockey for jockey in collection if jockey.name == jockey_name),None)

    def _search_horse_in_collection(self, horse_name)-> Horse | None:
        return next((horse for horse in self.horses if horse.name == horse_name),None)

    def _create_horse(self, horse_type, horse_name, horse_speed) -> Horse:
        return self.VALID_HORSE_TYPES[horse_type](horse_name, horse_speed)

    @staticmethod
    def _create_horse_race(race_type):
        return HorseRace(race_type)

    @staticmethod
    def _create_jockey(jockey_name: str, age: int)-> Jockey:
        return Jockey(jockey_name, age)