from abc import ABC,abstractmethod

from project.baked_food.baked_food import BakedFood
from project.drink.drink import Drink


class Table(ABC):
    MIN_VALID_CAPACITY = 0

    def __init__(self, table_number: int, capacity: int):
        self.table_number = table_number
        self.capacity = capacity
        self.food_orders: list[BakedFood] = []
        self.drink_orders: list[Drink] = []
        self.number_of_people: int = 0
        self.is_reserved: bool = False



    @property
    def sum_ordered_food_price(self):
        return sum(food.price for food in self.food_orders)

    @property
    def sum_ordered_drink_price(self):
        return sum(drink.price for drink in self.drink_orders)

    @property
    @abstractmethod
    def table_number(self):
        pass

    @table_number.setter
    @abstractmethod
    def table_number(self, value):
        pass

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value <= self.MIN_VALID_CAPACITY:
            raise ValueError("Capacity has to be greater than 0!")
        self.__capacity = value

    def reserve(self, number_of_people: int):
        self.number_of_people = number_of_people
        self.is_reserved = True


    def order_food(self,baked_food: BakedFood):
        self.food_orders.append(baked_food)

    def order_drink(self, drink: Drink):
        self.drink_orders.append(drink)



    def get_bill(self):
        return self.sum_ordered_food_price + self.sum_ordered_drink_price


    def clear(self):
        self.drink_orders.clear()
        self.food_orders.clear()
        self.is_reserved = False
        self.number_of_people = 0

    def get_order_foods(self):
        result = []
        for food in self.food_orders:
            result.append(repr(food))
        return result

    def get_ordered_drinks(self):
        result = []
        for drink in self.drink_orders:
            result.append(repr(drink))
        return result


    def free_table_info(self):
        if not self.is_reserved:
            result = [f"Table: {self.table_number}", f"Type: {self.__class__.__name__}", f"Capacity: {self.capacity}"]
            return "\n".join(result)



    def has_suitable_capacity(self, number_of_people):
        return self.capacity >= number_of_people





