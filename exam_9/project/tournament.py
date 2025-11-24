import re

from project.equipment.base_equipment import BaseEquipment
from project.equipment.elbow_pad import ElbowPad
from project.equipment.knee_pad import KneePad
from project.teams.base_team import BaseTeam
from project.teams.indoor_team import IndoorTeam
from project.teams.outdoor_team import OutdoorTeam


class Tournament:
    VALID_EQUIPMENT_TYPES = {"KneePad": KneePad,
                             "ElbowPad": ElbowPad}

    VALID_TEAM_TYPES = {"OutdoorTeam": OutdoorTeam,
                        "IndoorTeam": IndoorTeam}

    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.equipment: list[BaseEquipment] = []
        self.teams: list[BaseTeam] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        pattern = r"^[A-Za-z0-9]+$"
        if not re.fullmatch(pattern, value):
            raise ValueError("Tournament name should contain letters and digits only!")
        self.__name = value

    @staticmethod
    def search_object_in_collection(collection, obj_attribute_name, value):
        return next((o for o in collection if getattr(o, obj_attribute_name) == value), None)

    def add_equipment(self, equipment_type: str)-> str:
        if equipment_type not in self.VALID_EQUIPMENT_TYPES:
            raise Exception("Invalid equipment type!")
        new_equipment = self.VALID_EQUIPMENT_TYPES[equipment_type]()
        self.equipment.append(new_equipment)
        return f"{equipment_type} was successfully added."

    def add_team(self, team_type: str, team_name: str, country: str, advantage: int)-> str:
        if team_type not in self.VALID_TEAM_TYPES:
            raise Exception("Invalid team type!")
        if len(self.teams) == self.capacity:
            return "Not enough tournament capacity."
        new_team = self.VALID_TEAM_TYPES[team_type](team_name, country, advantage)
        self.teams.append(new_team)
        return f"{team_type} was successfully added."


    def sell_equipment(self, equipment_type: str, team_name: str):
        current_team: BaseTeam = self.search_object_in_collection(self.teams, "name", team_name)
        current_equipment: BaseEquipment = next((e for e in reversed(self.equipment) if e.__class__.__name__ == equipment_type), None)
        if current_team.budget < current_equipment.price:
            raise Exception("Budget is not enough!")
        self.equipment.remove(current_equipment)
        current_team.equipment.append(current_equipment)
        current_team.budget -= current_equipment.price
        return f"Successfully sold {equipment_type} to {team_name}."


    def remove_team(self, team_name: str):
        team_for_remove: BaseTeam = self.search_object_in_collection(self.teams, "name", team_name)
        if team_for_remove is None:
            raise Exception("No such team!")
        if team_for_remove.wins > 0:
            raise Exception(f"The team has {team_for_remove.wins} wins! Removal is impossible!")
        self.teams.remove(team_for_remove)
        return f"Successfully removed {team_name}."


    def increase_equipment_price(self, equipment_type: str):
        increased_equipment_prices = [equipment.increase_price() for equipment in self.equipment if equipment.__class__.__name__ == equipment_type]
        return f"Successfully changed {len(increased_equipment_prices)}pcs of equipment."


    def play(self, team_name1: str, team_name2: str):
        team_1: BaseTeam = self.search_object_in_collection(self.teams, "name", team_name1)
        team_2: BaseTeam = self.search_object_in_collection(self.teams, "name", team_name2)
        if type(team_1) != type(team_2):
            raise Exception("Game cannot start! Team types mismatch!")
        if team_1.team_strength == team_2.team_strength:
            return "No winner in this game."
        team_winner: BaseTeam = max(team_1, team_2, key= lambda team: team.team_strength)
        team_winner.win()
        return f"The winner is {team_winner.name}."

    def get_statistics(self):
        sorted_teams = sorted(self.teams, key= lambda team: -team.wins)
        result = [f"Tournament: {self.name}", f"Number of Teams: {len(self.teams)}", "Teams:"]

        for team in sorted_teams:
            result.append(team.get_statistics())

        return "\n".join(result)

































