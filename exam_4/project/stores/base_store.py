import re
from abc import ABC, abstractmethod

from project.products.base_product import BaseProduct


class BaseStore(ABC):
    MIN_CHAR_LENGTH_REQUIREMENT = 3
    MIN_CAPACITY_REQUIREMENT = 0
    PROFIT_PERCENTAGE = 10


    def __init__(self, name: str, location: str, capacity: int):
        self.name = name
        self.location = location
        self.capacity = capacity
        self.products: list[BaseProduct] = []


    @property
    def name(self):
        return self.__name 
    
    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Store name cannot be empty!")
        self.__name = value
        
    @property
    def location(self):
        return self.__location

    @location.setter
    def location(self, value: str):
        pattern = r"\S{3}"
        if not re.fullmatch(pattern, value):
            raise ValueError("Store location must be 3 chars long!")
        self.__location = value

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value < self.MIN_CAPACITY_REQUIREMENT:
            raise ValueError("Store capacity must be a positive number or 0!")
        self.__capacity = value

    def get_estimated_profit(self):
        total_profit = self.calculate_total_sum * (self.PROFIT_PERCENTAGE / 100)
        return f"Estimated future profit for {self.products_count} products is {total_profit:.2f}"

    @property
    @abstractmethod
    def store_type(self):
        pass


    def store_stats(self):
        result = [f"Store: {self.name}, location: {self.location}, available capacity: {self.capacity}"]
        products_collection = {}

        result.append(self.get_estimated_profit())
        result.append(f"**{str(self)} for sale:")
        for p in self.products:
            products_collection[p.model] = products_collection.get(p.model, 0) + 1
        sorted_products_collection = sorted(products_collection.items())
        for model, numbers in sorted_products_collection:
            avg_price_per_model = sum(p.price for p in self.products if p.model == model) / numbers
            result.append(f"{model}: {numbers}pcs, average price: {avg_price_per_model:.2f}")

        return "\n".join(result)

    # helpers
    def decrease_capacity(self,number_of_products):
        self.capacity -= number_of_products

    @property
    def calculate_total_sum(self):
        return sum(p.price for p in self.products)

    @property
    def products_count(self):
        return len(self.products)

    def add_product(self, product: BaseProduct):
        self.products.append(product)

    @property
    def has_products(self):
        return self.products_count > 0
