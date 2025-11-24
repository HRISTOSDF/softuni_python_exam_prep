from abc import ABC, abstractmethod


class Horse(ABC):
    MIN_NAME_LEN_REQUIREMENT = 4

    def __init__(self, name: str, speed: int):
        self.name = name
        self.speed = speed
        self.is_taken: bool = False

    @property
    @abstractmethod
    def max_speed(self):
        pass


    @property
    def speed(self):
        return self.__speed

    @speed.setter
    def speed(self, value):
        if value > self.max_speed:
            raise ValueError("Horse speed is too high!")
        self.__speed = value

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if len(value.strip()) < self.MIN_NAME_LEN_REQUIREMENT:
            raise ValueError(f"Horse name {value} is less than 4 symbols!")
        self.__name = value

    def change_horse_status(self):
        self.is_taken = True

    @abstractmethod
    def train(self):
        pass

