import re

from project.meals.meal import Meal


class Client:
    def __init__(self, phone_number: str):
        self.phone_number = phone_number
        self.shopping_cart: list[Meal] = []
        # self.bill = 0.0

        
        
    @property
    def phone_number(self):
        return self.__phone_number
    
    @phone_number.setter
    def phone_number(self, value):
        pattern = r"^0\d{9}$"
        if not re.fullmatch(pattern, value):
            raise ValueError("Invalid phone number!")
        self.__phone_number = value

    @property
    def total_meal_names(self):
        names = [meal.name for meal in self.shopping_cart]
        return ', '.join(names)

    @property
    def bill(self)-> float:
        return sum(float(meal.price * meal.quantity) for meal in self.shopping_cart)
        
    def add_meal(self, meals:list[Meal]):
        self.shopping_cart.extend(meals)

    def clear_shopping_cart(self):
        self.shopping_cart.clear()
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    