from project.rooms.room import Room


class AloneOld(Room):
    ROOM_COST = 10
    MEMBER_COUNT = 1

    def __init__(self, family_name: str, pension: float):
        super().__init__(family_name, pension, self.MEMBER_COUNT)

    @property
    def room_cost(self):
        return self.ROOM_COST
