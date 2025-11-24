from project.horse_specification.horse import Horse


class Jockey:
    MIN_AGE_REQUIREMENT = 18

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        self.horse: Horse = None

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name should contain at least one character!")
        self.__name = value

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < self.MIN_AGE_REQUIREMENT:
            raise ValueError("Jockeys must be at least 18 to participate in the race!")
        self.__age = value

    @property
    def has_a_horse(self):
        return self.horse is not None
















