from project.client import Client
from project.meals.dessert import Dessert
from project.meals.main_dish import MainDish
from project.meals.meal import Meal
from project.meals.starter import Starter


class FoodOrdersApp:
    MIN_MEAL_COUNT_REQUIREMENT_TO_SHOW_MENU = 5
    INITIAL_RECEIPT_NIMBER = 1

    def __init__(self):
        self.menu: list[Meal] = []
        self.clients_list: list[Client] = []
        self.receipt_id: int = 1



    def register_client(self,client_phone_number: str)-> str:
        if self._search_client_in_collection(client_phone_number) is not None:
            raise Exception("The client has already been registered!")
        new_client = self._create_client(client_phone_number)
        self.clients_list.append(new_client)
        return f"Client {client_phone_number} registered successfully."

    def add_meals_to_menu(self, *meals: Meal)-> None:
        for meal in meals:
            if isinstance(meal, (Starter,MainDish,Dessert)):
                self.menu.append(meal)

    def show_menu(self):
        result = []
        if not self._check_menu_is_ready():
            raise Exception("The menu is not ready!")
        for meal in self.menu:
            result.append(meal.details())
        return '\n'.join(result)

    def add_meals_to_shopping_cart(self,client_phone_number: str, **meal_names_and_quantities):
        pre_shopping_cart = []
        temp_changes = {}

        if not self._check_menu_is_ready():
            raise Exception("The menu is not ready!")
        current_client = self._search_client_in_collection(client_phone_number)
        if current_client is None:
            self.register_client(client_phone_number)

        current_client = self._search_client_in_collection(client_phone_number)

        for meal_name, desire_quantity in meal_names_and_quantities.items():
            meal = self._search_meal_in_collection(meal_name)
            if meal is None:
                raise Exception(f"{meal_name} is not on the menu!")
            if meal.quantity < desire_quantity:
                raise Exception(f"Not enough quantity of {meal.__class__.__name__}: {meal_name}!")
            meal_copy = meal.create_meal(meal.name, meal.price, desire_quantity)
            pre_shopping_cart.append(meal_copy)
            temp_changes[meal] = desire_quantity

        for meal_obj, quantity in temp_changes.items():
            meal_obj.quantity -= quantity


        current_client.add_meal(pre_shopping_cart)
        return f"Client {client_phone_number} successfully ordered {current_client.total_meal_names} for {current_client.bill:.2f}lv."


    def cancel_order(self,client_phone_number: str):
        current_client = self._search_client_in_collection(client_phone_number)
        if not current_client.shopping_cart:
            raise Exception("There are no ordered meals!")
        for cart_meal in current_client.shopping_cart:
            matching_meal = self._search_meal_in_collection(cart_meal.name)
            if matching_meal:
                matching_meal.quantity += cart_meal.quantity
        current_client.clear_shopping_cart()
        return f"Client {client_phone_number} successfully canceled his order."


    def finish_order(self,client_phone_number: str):
        current_client = self._search_client_in_collection(client_phone_number)
        if not current_client.shopping_cart:
            raise Exception("There are no ordered meals!")
        total_paid_money = current_client.bill
        current_receipt_id = self.receipt_id
        self._increment_receipt_id()
        current_client.clear_shopping_cart()
        return f"Receipt #{current_receipt_id} with total amount of {total_paid_money:.2f} was successfully paid for {client_phone_number}."

    def __str__(self):
        return f"Food Orders App has {len(self.menu)} meals on the menu and {len(self.clients_list)} clients."









    #Helper Methods

    def _increment_receipt_id(self):
        self.receipt_id += 1

    def _search_meal_in_collection(self,name):
        return next((meal for meal in self.menu if meal.name == name),None)

    def _check_menu_is_ready(self):
        return len(self.menu) >= self.MIN_MEAL_COUNT_REQUIREMENT_TO_SHOW_MENU

    def _search_client_in_collection(self,client_phone_number)-> Client| None:
        return next((client for client in self.clients_list if client.phone_number == client_phone_number),None)

    @staticmethod
    def _create_client(client_phone_number)-> Client:
        return Client(client_phone_number)