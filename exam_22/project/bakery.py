from project.baked_food.baked_food import BakedFood
from project.baked_food.bread import Bread
from project.baked_food.cake import Cake
from project.drink.drink import Drink
from project.drink.tea import Tea
from project.drink.water import Water
from project.table.inside_table import InsideTable
from project.table.outside_table import OutsideTable
from project.table.table import Table


class Bakery:
    VALID_FOOD_TYPE = {"Bread": Bread,
                       "Cake": Cake}

    VALID_DRINK_TYPE = {"Tea": Tea,
                        "Water": Water}

    VALID_TABLE_TYPE = {"InsideTable": InsideTable,
                        "OutsideTable": OutsideTable}


    def __init__(self, name: str):
        self.name = name
        self.food_menu:list[BakedFood] = []
        self.drinks_menu: list[Drink] = []
        self.tables_repository:list[Table] = []
        self.total_income = 0



    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty string or white space!")
        self.__name = value

    def add_food (self, food_type: str, name: str, price: float):
        if food_type in self.VALID_FOOD_TYPE:
            if self._find_food_by_name(name) is not None:
                raise Exception(f"{food_type} {name} is already in the menu!")
            new_food = self.VALID_FOOD_TYPE[food_type](name, price)
            self.food_menu.append(new_food)
            return f"Added {name} ({food_type}) to the food menu"


    def add_drink (self,drink_type: str, name: str, portion: float, brand:str):
        if drink_type in self.VALID_DRINK_TYPE:
            if self._find_drink_by_name(name) is not None:
                raise Exception(f"{drink_type} {name} is already in the menu!")
            new_drink = self.VALID_DRINK_TYPE[drink_type](name, portion, brand)
            self.drinks_menu.append(new_drink)
            return f"Added {name} ({brand}) to the drink menu"


    def add_table (self,table_type: str, table_number: int, capacity: int):
        if table_type in self.VALID_TABLE_TYPE:
            if self._find_table_by_number(table_number) is not None:
                raise Exception(f"Table {table_number} is already in the bakery!")
            new_table = self.VALID_TABLE_TYPE[table_type](table_number, capacity)
            self.tables_repository.append(new_table)
            return f"Added table number {table_number} in the bakery"


    def reserve_table (self,number_of_people: int):
        current_table = self._find_suitable_table(number_of_people)
        if current_table is None:
            return f"No available table for {number_of_people} people"
        current_table.reserve(number_of_people)
        return f"Table {current_table.table_number} has been reserved for {number_of_people} people"

    def order_food (self,table_number: int, *food_name: str):
        result = []
        foods_not_in_menu = []
        current_table =  self._find_table_by_number(table_number)
        if current_table is None:
            return f"Could not find table {table_number}"

        for name in  food_name:
            food = self._find_food_by_name(name)
            if food is None:
                foods_not_in_menu.append(name)
            else:
                current_table.order_food(food)
        result.append(f"Table {table_number} ordered:")
        result.extend(current_table.get_order_foods())

        if foods_not_in_menu:
            result.append(f"{self.name} does not have in the menu:")
            result.extend(foods_not_in_menu)
        return "\n".join(result)


    def order_drink (self,table_number: int, *drinks_name: str):
        result = []
        drinks_not_in_menu = []
        current_table =  self._find_table_by_number(table_number)
        if current_table is None:
            return f"Could not find table {table_number}"

        for name in drinks_name:
            drink = self._find_drink_by_name(name)
            if drink is None:
                drinks_not_in_menu.append(name)
            else:
                current_table.order_drink(drink)
        result.append(f"Table {table_number} ordered:")
        result.extend(current_table.get_ordered_drinks())

        if drinks_not_in_menu:
            result.append(f"{self.name} does not have in the menu:")
            result.extend(drinks_not_in_menu)
        return "\n".join(result)


    def leave_table (self, table_number: int):
        result = []
        current_table = self._find_table_by_number(table_number)
        result.append(f"Table: {table_number}")
        table_bill = current_table.get_bill()
        result.append(f"Bill: {table_bill:.2f}")

        self.total_income += table_bill
        current_table.clear()

        return "\n".join(result)


    def get_free_tables_info(self):
        free_table_result = []
        for table in self.tables_repository:
            current_table_info = table.free_table_info()
            if current_table_info:
                free_table_result.append(current_table_info)
        return "\n".join(free_table_result)


    def get_total_income(self):
        return f"Total income: {self.total_income:.2f}lv"




    #Helper methods
    def _find_suitable_table(self, number_of_people):
        return next((table for table in self.tables_repository if not table.is_reserved and table.has_suitable_capacity(number_of_people)),None)

    def _find_table_by_number(self, number):
        return next((table for table in self.tables_repository if table.table_number == number),None)


    def _find_food_by_name(self,name):
        return next((food for food in self.food_menu if food.name == name),None)

    def _find_drink_by_name(self, name):
        return next((drink for drink in self.drinks_menu if drink.name == name),None)
