from project.appliances.appliance import Appliance
from project.appliances.fridge import Fridge
from project.appliances.laptop import Laptop
from project.appliances.tv import TV
from project.people.child import Child
from project.rooms.room import Room


class YoungCoupleWithChildren(Room):
    ROOM_COST = 30
    MEMBER_COUNT = 2

    def __init__(self, family_name: str, salary_one: float, salary_two: float, *children):
        total_members = self.MEMBER_COUNT + len(children)
        super().__init__(family_name, salary_one + salary_two, total_members)
        self.appliances: list[Appliance] = [TV() , Fridge(), Laptop()] * self.members_count
        self.children: list[Child]= list(children)
        self.calculate_expenses(self.appliances, self.children)

    @property
    def room_cost(self):
        return self.ROOM_COST