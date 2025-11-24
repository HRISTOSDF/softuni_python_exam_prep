from abc import ABC,abstractmethod

from project.equipment.base_equipment import BaseEquipment


class BaseTeam(ABC):
    def __init__(self,name: str, country: str, advantage: int, budget: float):
        self.name = name
        self.country = country
        self.advantage = advantage
        self.budget = budget
        self.wins: int = 0
        self.equipment: list[BaseEquipment] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if value.strip() == "":
            raise ValueError("Team name cannot be empty!")
        self.__name = value

    @property
    def country(self):
        return self.__country

    @country.setter
    def country(self, value):
        if len(value.strip()) < 2:
            raise ValueError("Team country should be at least 2 symbols long!")
        self.__country = value

    @property
    def advantage(self):
        return self.__advantage

    @advantage.setter
    def advantage(self, value):
        if value <= 0:
            raise ValueError("Advantage must be greater than zero!")
        self.__advantage = value


    @property
    def total_team_protection(self):
        return sum(eqp.protection for eqp in self.equipment)

    @property
    def team_strength(self):
        return self.advantage + self.total_team_protection


    @abstractmethod
    def win(self):
        pass



    def get_statistics(self):
        result = [f"Name: {self.name}",
                  f"Country: {self.country}",
                  f"Advantage: {self.advantage} points",
                  f"Budget: {self.budget:.2f}EUR",
                  f"Wins: {self.wins}"]

        total_price_of_team_equipment = sum(eqp.price for eqp in self.equipment)
        result.append(f"Total Equipment Price: {total_price_of_team_equipment:.2f}")

        average = int(self.total_team_protection / len(self.equipment)) if self.equipment else 0
        result.append(f"Average Protection: {average}")

        return "\n".join(result)














