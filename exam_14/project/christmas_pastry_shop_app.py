from project.booths.booth import Booth
from project.booths.open_booth import OpenBooth
from project.booths.private_booth import PrivateBooth
from project.delicacies.delicacy import Delicacy
from project.delicacies.gingerbread import Gingerbread
from project.delicacies.stolen import Stolen


class ChristmasPastryShopApp:
    INITIAL_INCOME = 0.0

    VALID_DELICACY_TYPES = {"Gingerbread": Gingerbread,
                            "Stolen": Stolen}

    VALID_BOOTH_TYPES = {"Open Booth": OpenBooth,
                         "Private Booth": PrivateBooth}

    def __init__(self):
        self.income: float = self.INITIAL_INCOME
        self.booths: list[Booth] = []
        self.delicacies: list[Delicacy] = []

    def add_delicacy(self,type_delicacy: str, name: str, price: float)-> str:
        if self._search_delicacy_in_collection(self.delicacies, name) is not None:
            raise Exception(f"{name} already exists!")
        if type_delicacy not in self.VALID_DELICACY_TYPES:
            raise Exception(f"{type_delicacy} is not on our delicacy menu!")
        new_delicacy = self._create_delicacy(type_delicacy, name, price)
        self.delicacies.append(new_delicacy)
        return f"Added delicacy {name} - {type_delicacy} to the pastry shop."

    def add_booth(self,type_booth: str, booth_number: int, capacity: int)-> str:
        if self._search_booth_in_booth_collection(booth_number) is not None:
            raise Exception(f"Booth number {booth_number} already exists!")
        if type_booth not in self.VALID_BOOTH_TYPES:
            raise Exception(f"{type_booth} is not a valid booth!")
        new_booth = self._create_booth(type_booth, booth_number, capacity)
        self.booths.append(new_booth)
        return f"Added booth number {booth_number} in the pastry shop."

    def reserve_booth(self,number_of_people: int)-> str:
        current_booth = self._search_unreserved_booth(number_of_people)
        if current_booth is None:
            raise Exception(f"No available booth for {number_of_people} people!")
        current_booth.reserve(number_of_people)
        return f"Booth {current_booth.booth_number} has been reserved for {number_of_people} people."

    def order_delicacy(self,booth_number: int, delicacy_name: str)-> str:
        current_booth = self._search_booth_in_booth_collection(booth_number)
        if current_booth is None:
            raise Exception(f"Could not find booth {booth_number}!")
        current_delicacy = self._search_delicacy_in_collection(self.delicacies, delicacy_name)
        if current_delicacy is None:
            raise Exception(f"No {delicacy_name} in the pastry shop!")
        current_booth.add_delicacy_order(current_delicacy)
        return f"Booth {booth_number} ordered {delicacy_name}."

    def leave_booth(self,booth_number: int)-> str:
        current_booth = self._search_booth_in_booth_collection(booth_number)
        booth_income = current_booth.total_bill
        self.income += booth_income
        current_booth.remove_delicacy_orders()
        current_booth.free_booth()
        current_booth.reset_price()
        return f"Booth {booth_number}:\nBill: {booth_income:.2f}lv."

    def get_income(self)-> str:
        return f"Income: {self.income:.2f}lv."



    #Helper Methods
    def _search_unreserved_booth(self, number_of_people)-> Booth|None:
        return next((booth for booth in self.booths if not booth.is_reserved and booth.capacity >= number_of_people),None)

    def _create_booth(self, type_booth, booth_number, capacity)-> Booth:
        return self.VALID_BOOTH_TYPES[type_booth](booth_number,capacity)

    def _search_booth_in_booth_collection(self,booth_number)-> Booth|None:
        return next((booth for booth in self.booths if booth.booth_number == booth_number),None)

    def _create_delicacy(self,type_delicacy,name,price)-> Delicacy:
        return self.VALID_DELICACY_TYPES[type_delicacy](name, price)


    @staticmethod
    def _search_delicacy_in_collection(collection: list[Delicacy], name)-> Delicacy| None:
        return next((delicacy for delicacy in collection if delicacy.name == name),None)








