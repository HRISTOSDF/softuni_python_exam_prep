
from project.jockey import Jockey


class HorseRace:
    VALID_RACE_TYPES = ["Winter", "Spring", "Autumn","Summer"]
    MIN_NUMBER_OF_PARTICIPANTS_TO_START_THE_RACE = 2


    def __init__(self,race_type: str):
        self.race_type = race_type
        self.jockeys: list[Jockey] = []

    @property
    def race_type(self):
        return self.__race_type

    @race_type.setter
    def race_type(self, value):
        if value not in self.valid_race_types:
            raise ValueError("Race type does not exist!")
        self.__race_type = value

    @property
    def valid_race_types(self):
        return self.VALID_RACE_TYPES

    @property
    def can_start_the_race(self):
        return len(self.jockeys) >= self.MIN_NUMBER_OF_PARTICIPANTS_TO_START_THE_RACE

    @property
    def fastest_horse(self):
        fastest_horse = sorted([j for j in self.jockeys if j.horse], key= lambda j: -j.horse.speed)
        return fastest_horse[0]

    @classmethod
    def create(cls, race_type):
        return cls(race_type)

    def add_jockey(self, jokey: Jockey):
        self.jockeys.append(jokey)


    def _get_jockey_by_name_from_race(self, jockey_name)->Jockey|None:
        return next((jockey for jockey in self.jockeys if jockey.name == jockey_name),None)

    def jockey_in_race_list(self, jockey_name):
        return self._get_jockey_by_name_from_race(jockey_name) is not None

