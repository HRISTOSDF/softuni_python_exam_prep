from abc import ABC,abstractmethod


class BaseDecoration(ABC):
    def __init__(self, comfort: int, price: float):
        self.comfort = comfort
        self.price = price

    @property
    @abstractmethod
    def get_price(self):
        pass


    @property
    @abstractmethod
    def get_comfort(self):
        pass


