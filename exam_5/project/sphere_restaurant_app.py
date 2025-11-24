from project.clients.base_client import BaseClient
from project.clients.regular_client import RegularClient
from project.clients.vip_client import VIPClient
from project.waiters.base_waiter import BaseWaiter
from project.waiters.full_time_waiter import FullTimeWaiter
from project.waiters.half_time_waiter import HalfTimeWaiter


class SphereRestaurantApp:
    VALID_WAITER_TYPE = {"FullTimeWaiter":FullTimeWaiter,
                         "HalfTimeWaiter": HalfTimeWaiter}
    VALID_CLIENTS = {"RegularClient": RegularClient,
                     "VIPClient": VIPClient}


    def __init__(self):
        self.waiters: list[BaseWaiter] = []
        self.clients: list[BaseClient] = []


    @staticmethod
    def search_if_obj_exist(collection: list[BaseWaiter| BaseClient], attribute_name:str, searched_name:str)-> BaseWaiter| BaseClient | None:
        return next((o for o in collection if getattr(o, attribute_name) == searched_name),None)


    def hire_waiter(self, waiter_type: str, waiter_name: str, hours_worked: int)->str:
        if waiter_type not in self.VALID_WAITER_TYPE:
            return f"{waiter_type} is not a recognized waiter type."
        if self.search_if_obj_exist(self.waiters, "name", waiter_name):
            return f"{waiter_name} is already on the staff."

        new_waiter = self.VALID_WAITER_TYPE[waiter_type](waiter_name, hours_worked)
        self.waiters.append(new_waiter)
        return f"{waiter_name} is successfully hired as a {waiter_type}."

    def admit_client(self, client_type: str, client_name: str)-> str:
        if client_type not in self.VALID_CLIENTS:
            return f"{client_type} is not a recognized client type."
        if self.search_if_obj_exist(self.clients, "name", client_name):
            return f"{client_name} is already a client."

        new_client = self.VALID_CLIENTS[client_type](client_name)
        self.clients.append(new_client)
        return f"{client_name} is successfully admitted as a {client_type}."


    def process_shifts(self, waiter_name: str)->str:
        current_waiter: BaseWaiter = self.search_if_obj_exist(self.waiters, "name", waiter_name)
        if current_waiter is None:
            return f"No waiter found with the name {waiter_name}."
        return current_waiter.report_shift()


    def process_client_order(self, client_name: str, order_amount: float)-> str:
        current_client: BaseClient = self.search_if_obj_exist(self.clients, "name", client_name)
        if current_client is None:
            return f"{client_name} is not a registered client."
        points_earned = current_client.earning_points(order_amount)
        return f"{client_name} earned {points_earned} points from the order."


    def apply_discount_to_client(self,client_name: str):
        current_client: BaseClient = self.search_if_obj_exist(self.clients, "name", client_name)
        if current_client is None:
            return f"{client_name} cannot get a discount because this client is not admitted!"

        discount_percentage, remaining_points = current_client.apply_discount()
        return f"{client_name} received a {discount_percentage}% discount. Remaining points {remaining_points}"

    def generate_report(self):
        result = []
        total_earnings = sum(waiter.calculate_earnings() for waiter in self.waiters)
        total_clients_unused_points = sum(client.points for client in self.clients)
        sorted_waiters: list[BaseWaiter] = sorted(self.waiters, key=lambda w: - w.calculate_earnings())
        result.append("$$ Monthly Report $$")
        result.append(f"Total Earnings: ${total_earnings:.2f}")
        result.append(f"Total Clients Unused Points: {total_clients_unused_points}")
        result.append(f"Total Clients Count: {len(self.clients)}")
        result.append("** Waiter Details **")

        for waiter in sorted_waiters:
            result.append(str(waiter))

        return "\n".join(result)




























