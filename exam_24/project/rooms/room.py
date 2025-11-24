

from project.appliances.appliance import Appliance
from project.people.child import Child


class Room:
    ROOM_COST = 0

    def __init__(self,name: str, budget: float, members_count: int):
        self.family_name = name
        self.budget = budget
        self.members_count = members_count
        self.children: list[Child] = []
        self.expenses = 0
        self.appliances:list[Appliance] = []

    @property
    def expenses(self):
        return self.__expenses

    @expenses.setter
    def expenses(self, value):
        if value < 0:
            raise ValueError("Expenses cannot be negative")
        self.__expenses = value

    @property
    def room_cost(self):
        return self.ROOM_COST


    def calculate_expenses(self,*args: list[Child | Appliance]):
        total = 0
        for el in args:
            for obj in el:
                total += obj.get_monthly_expense()
        self.expenses = total

    @property
    def total_costs(self):
        return self.room_cost + self.expenses

    def reduce_budget(self):
        self.budget -= self.total_costs


    def has_enough_budget(self):
        return self.budget >= self.total_costs

    @property
    def appliances_monthly_costs(self):
        total_costs = 0
        for app in self.appliances:
            total_costs += app.get_monthly_expense()
        return total_costs



