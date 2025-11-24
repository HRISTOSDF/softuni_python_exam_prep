from project.appliances.appliance import Appliance
from project.appliances.fridge import Fridge
from project.appliances.stove import Stove
from project.appliances.tv import TV
from project.rooms.room import Room


class OldCouple(Room):
    ROOM_COST = 15
    MEMBER_COUNT = 2

    def __init__(self, family_name: str, pension_one: float,  pension_two: float):
        super().__init__(family_name, pension_one + pension_two, self.MEMBER_COUNT)

        self.appliances: list[Appliance] = [TV() , Fridge(), Stove()] * self.members_count
        self.calculate_expenses(self.appliances)

    @property
    def room_cost(self):
        return self.ROOM_COST