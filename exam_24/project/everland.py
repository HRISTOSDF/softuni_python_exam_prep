from project.rooms.room import Room


class Everland:
    def __init__(self):
        self.rooms: list[Room] = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    def get_monthly_consumptions(self):
        total_expenses = 0
        for r in self.rooms:
            total_expenses += r.total_costs
        return f"Monthly consumption: {total_expenses:.2f}$."

    def pay(self):
        result = []
        rooms_to_replace = []
        for room in self.rooms:
            if room.has_enough_budget():
                room.reduce_budget()
                result.append(f"{room.family_name} paid {room.total_costs:.2f}$ and have {room.budget:.2f}$ left.")
            else:
                result.append(f"{room.family_name} does not have enough budget and must leave the hotel.")
                rooms_to_replace.append(room)
        for r in rooms_to_replace:
            self.rooms.remove(r)

        return "\n".join(result)

    def status(self):
        total_members = 0

        result = []
        for room in self.rooms:
            total_members += room.members_count
            result.append(f"{room.family_name} with {room.members_count} members. Budget: {room.budget:.2f}$, Expenses: {room.expenses:.2f}$")
            if room.children:
                for i in range(len(room.children)):
                    result.append(f"--- Child {i + 1} monthly cost: {room.children[i].get_monthly_expense():.2f}$")
            result.append(f"--- Appliances monthly cost: {room.appliances_monthly_costs:.2f}$")
        result.insert(0, f"Total population: {total_members}")

        return "\n".join(result)








