from abc import ABC, abstractmethod


class BaseClient(ABC):
    VALID_MEMBERSHIP_TYPES = ["Regular", "VIP"]

    def __init__(self, name: str, membership_type: str):
        self.name = name
        self.membership_type = membership_type
        self.points: int = 0


    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if value.strip() == '':
            raise ValueError("Client name should be determined!")
        self.__name = value
        
        
    @property
    def membership_type(self):
        return  self.__membership_type

    @membership_type.setter
    def membership_type(self, value):
        if value not in self.VALID_MEMBERSHIP_TYPES:
            raise ValueError("Invalid membership type. Allowed types: Regular, VIP.")
        self.__membership_type = value

    @abstractmethod
    def earning_points(self, order_amount: float):
        pass


    def apply_discount(self):
        if self.points >= 100:
            self.points -= 100
            return 10, self.points
        if self.points >= 50:
            self.points -= 50
            return 5, self.points
        return 0, self.points























