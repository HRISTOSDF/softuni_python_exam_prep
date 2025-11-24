from abc import ABC, abstractmethod


class Delicacy(ABC):
    MIN_REQUIRED_PRICE = 0.0

    def __init__(self, name: str, portion: int, price: float):
        self.name = name
        self.portion = portion
        self.price = price


    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be null or whitespace!")
        self.__name = value


    @property
    def price(self):
        return  self.__price

    @price.setter
    def price(self, value):
        if value <= self.MIN_REQUIRED_PRICE:
            raise ValueError("Price cannot be less or equal to zero!")
        self.__price = value


    def details(self) -> str:
        return f"{self.__class__.__name__} {self.name}: {self.portion}g - {self.price:.2f}lv."



















