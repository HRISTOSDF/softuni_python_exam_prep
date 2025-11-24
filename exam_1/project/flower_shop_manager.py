from project.clients.base_client import BaseClient
from project.clients.business_client import BusinessClient
from project.clients.regular_client import RegularClient
from project.plants.base_plant import BasePlant
from project.plants.flower import Flower
from project.plants.leaf_plant import LeafPlant


class FlowerShopManager:
    INITIAL_INCOME = 0.0
    VALID_PLANTS = {"Flower": Flower,
                    "LeafPlant": LeafPlant}

    VALID_CLIENTS = {"RegularClient": RegularClient,
                     "BusinessClient": BusinessClient}

    def __init__(self):
        self.income: float = self.INITIAL_INCOME
        self.plants: list[BasePlant] = []
        self.clients: list[BaseClient] = []

    def add_plant(self,plant_type: str, plant_name: str, plant_price: float, plant_water_needed: int, plant_extra_data: str):
        if plant_type not in self.VALID_PLANTS:
            raise ValueError("Unknown plant type!")
        new_plant = self.VALID_PLANTS[plant_type](plant_name,plant_price, plant_water_needed, plant_extra_data)
        self.plants.append(new_plant)
        return f"{plant_name} is added to the shop as {plant_type}."


    def add_client(self,client_type: str, client_name: str, client_phone_number: str):
        if client_type not in self.VALID_CLIENTS:
            raise ValueError("Unknown client type!")
        if self._find_client_by_phone_number(client_phone_number) is not None:
            raise ValueError("This phone number has been used!")
        new_client = self.VALID_CLIENTS[client_type](client_name, client_phone_number)
        self.clients.append(new_client)
        return f"{client_name} is successfully added as a {client_type}."


    def sell_plants(self, client_phone_number: str, plant_name: str, plant_quantity: int):
        client = self._find_client_by_phone_number(client_phone_number)
        if client is None:
            raise ValueError("Client not found!")
        plants = self._find_plants_by_name(plant_name)
        if not plants:
            raise ValueError("Plants not found!")
        if len(plants) < plant_quantity:
            return "Not enough plant quantity."
        for plant in plants[:plant_quantity]:
            self.plants.remove(plant)
        current_order = self._calculate_income(client, plants[:plant_quantity])
        self.income += current_order
        client.update_total_orders()
        client.update_discount()
        return f"{plant_quantity}pcs. of {plant_name} plant sold for {current_order:.2f}"


    def remove_plant(self,plant_name: str):
        plant = self._find_plants_by_name(plant_name)
        if not plant:
            return "No such plant name."
        self.plants.remove(plant[0])
        return f"Removed {plant[0].plant_details()}"


    def remove_clients(self):
        zero_orders_clients = self._find_clients_zero_orders()
        for c in zero_orders_clients:
            self.clients.remove(c)
        return f"{len(zero_orders_clients)} client/s removed."


    def shop_report(self):
        unsold_plants = {}
        for plant in self.plants:
            if plant.name not in unsold_plants:
                unsold_plants[plant.name] = 0
            unsold_plants[plant.name] += 1
        total_orders = sum(c.total_orders for c in self.clients)
        result = ["~Flower Shop Report~", f"Income: {self.income:.2f}",
                  f"Count of orders: {total_orders}",
                  f"~~Unsold plants: {sum(unsold_plants.values())}~~"]
        sorted_plants = sorted(unsold_plants.items(),key= lambda kvp: (-kvp[1], kvp[0]))
        for plant_name, count in sorted_plants:
            result.append(f"{plant_name}: {count}")
        result.append(f"~~Clients number: {len(self.clients)}~~")
        sorted_clients = sorted(self.clients, key= lambda c: (-c.total_orders, c.phone_number))
        for c in sorted_clients:
            result.append(c.client_details())

        return "\n".join(result)





    #Helper methods
    @staticmethod
    def _calculate_income(client: BaseClient, plants: list[BasePlant]):
        total_plant_price = sum(p.price for p in plants)
        return total_plant_price * client.current_discount

    def _find_client_by_phone_number(self, phone_number):
        return next((c for c in self.clients if c.phone_number == phone_number),None)

    def _find_plants_by_name(self, name):
        return [p for p in self.plants if p.name == name]

    def _find_clients_zero_orders(self):
        return [c for c in self.clients if c.total_orders == 0]

