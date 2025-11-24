from abc import ABC, abstractmethod

from project.delicacies.delicacy import Delicacy


class Booth(ABC):
    MIN_CAPACITY_REQUIREMENT = 0
    INITIAL_PRICE_FOR_RESERVATION = 0.0

    def __init__(self, booth_number: int,  capacity: int):
        self.booth_number = booth_number
        self.capacity = capacity
        self.delicacy_orders: list[Delicacy] = []
        self.price_for_reservation = self.INITIAL_PRICE_FOR_RESERVATION
        self.is_reserved: bool = False

    @property
    def total_delicacy_prices(self):
        return sum(p.price for p in self.delicacy_orders)

    @property
    def total_bill(self):
        return self.price_for_reservation + self.total_delicacy_prices

    @property
    def capacity(self):
        return self.__capacity
    
    @capacity.setter
    def capacity(self, value):
        if value < self.MIN_CAPACITY_REQUIREMENT:
            raise ValueError("Capacity cannot be a negative number!")
        self.__capacity = value

    @abstractmethod
    def reserve(self, number_of_people: int):
        pass

    #Helper Methods

    def add_delicacy_order(self,delicacy: Delicacy) -> None:
        self.delicacy_orders.append(delicacy)

    def remove_delicacy_orders(self) -> None:
        self.delicacy_orders.clear()


    def reserve_booth(self) -> None:
        self.is_reserved = True

    def free_booth(self):
        self.is_reserved = False

    def reset_price(self) -> None:
        self.price_for_reservation = self.INITIAL_PRICE_FOR_RESERVATION







