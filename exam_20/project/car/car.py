from abc import ABC,abstractmethod


class Car(ABC):
    MIN_MODEL_NAME_LENGTH = 4

    def __init__(self, model: str, speed_limit: int):
        self.model = model
        self.speed_limit = speed_limit
        self.is_taken: bool = False


    @property
    @abstractmethod
    def min_speed_limit(self):
        pass

    @property
    @abstractmethod
    def max_speed_limit(self):
        pass

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, value):
        if len(value) < self.MIN_MODEL_NAME_LENGTH:
            raise ValueError(f"Model {value} is less than 4 symbols!")
        self.__model = value

    @property
    def speed_limit(self):
        return self.__speed_limit

    @speed_limit.setter
    def speed_limit(self, value):
        if not self.min_speed_limit <= value <= self.max_speed_limit:
            raise ValueError(f"Invalid speed limit! Must be between {self.min_speed_limit} and {self.max_speed_limit}!")
        self.__speed_limit = value


    def change_status(self):
        self.is_taken = not self.is_taken