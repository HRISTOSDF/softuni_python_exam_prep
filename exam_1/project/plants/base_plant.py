from abc import ABC, abstractmethod


class BasePlant(ABC):
    MIN_VALID_PRICE = 0.0
    MIN_WATER_QUANTITY = 1
    MAX_WATER_QUANTITY = 2000

    def __init__(self, name: str, price: float, water_needed: int):
        self.name = name
        self.price = price
        self.water_needed = water_needed

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Plant name cannot be null or empty!")
        self.__name = value

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= self.MIN_VALID_PRICE:
            raise ValueError("Price must be greater than zero!")
        self.__price = value

    @property
    def water_needed(self):
        return self.__water_needed

    @water_needed.setter
    def water_needed(self, value):
        if not self.MIN_WATER_QUANTITY <= value <= self.MAX_WATER_QUANTITY:
            raise ValueError("Water needed must be between 1 and 2000 ml!")
        self.__water_needed = value

    @abstractmethod
    def plant_details(self):
        pass


