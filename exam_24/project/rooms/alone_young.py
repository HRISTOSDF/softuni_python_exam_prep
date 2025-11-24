from project.appliances.appliance import Appliance
from project.appliances.tv import TV
from project.rooms.room import Room


class AloneYoung(Room):
    ROOM_COST = 10
    MEMBER_COUNT = 1

    def __init__(self, family_name: str, salary: float):
        super().__init__(family_name, salary, self.MEMBER_COUNT)
        self.appliances: list[Appliance] = [TV()] * self.MEMBER_COUNT
        self.calculate_expenses(self.appliances)


    @property
    def room_cost(self):
        return self.ROOM_COST
