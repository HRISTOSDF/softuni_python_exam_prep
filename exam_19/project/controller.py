from collections import deque

from project.player import Player
from project.supply.drink import Drink
from project.supply.food import Food
from project.supply.supply import Supply
from typing import Iterable


class Controller:



    def __init__(self):
        self.players: list[Player] = []
        self.supplies: list[Supply] = []
        self.supply_mapper = {"Drink": self._find_last_supplied_drink,
                              "Food": self._find_last_supplied_food}



    def add_player(self,*args:Player):
        added_player_names = []
        for player in args:
            if player not in self.players:
                self.players.append(player)
                added_player_names.append(player.name)
        return f"Successfully added: {', '.join(added_player_names)}"


    def add_supply(self,*args: Supply):
        for product in args:
            self.supplies.append(product)

    def sustain(self,player_name: str, sustenance_type: str):
        current_player = self._find_player_by_name(player_name)
        if current_player is not None and not current_player.need_sustenance:
            return f"{player_name} have enough stamina."
        if sustenance_type in self.supply_mapper:
            product = self.supply_mapper[sustenance_type]()
            current_player.increase_stamina(product.energy)
            return f"{player_name} sustained successfully with {product.name}."



    def duel(self,first_player_name: str, second_player_name: str):
        players_can_not_participate_in_duel = []
        duel_players: list[Player] = []
        first_player = self._find_player_by_name(first_player_name)
        second_player = self._find_player_by_name(second_player_name)
        duel_players.append(first_player)
        duel_players.append(second_player)
        for player in duel_players:
            if not player.can_participate_duel:
                players_can_not_participate_in_duel.append(f"Player {player.name} does not have enough stamina.")
        if players_can_not_participate_in_duel:
            return "\n".join(players_can_not_participate_in_duel)

        players = self.sort_players_by_stamina(duel_players)
        players = deque(players)

        for _ in range(len(duel_players)):
            attacking_player_force = players[0].player_force
            attacked_player: Player = players[1]
            attacked_player.reduce_stamina(attacking_player_force)
            if not attacked_player.can_participate_duel:
                return f"Winner: {players[0].name}"
            players.rotate(-1)
        winner = self.sort_players_by_stamina(players)[-1]
        return f"Winner: {winner.name}"



    def next_day(self):
        for player in self.players:
            player.reduce_stamina(player.index_of_reducing_stamina)
        for player in self.players:
            self.sustain(player.name, "Food")
            self.sustain(player.name, "Drink")


    def __str__(self):
        result = []
        for player in self.players:
            result.append(str(player))
        for food in self.supplies:
            result.append(food.details())
        return '\n'.join(result)








    #Helper methods
    @staticmethod
    def sort_players_by_stamina(players: Iterable[Player]):
        return sorted(players, key= lambda s: s.stamina)


    def _find_player_by_name(self,player_name):
        return next((player for player in self.players if player.name == player_name),None)

    def _find_last_supplied_drink(self):
        for i in range(len(self.supplies) - 1, -1, -1):
            if isinstance(self.supplies[i], Drink):
                return self.supplies.pop(i)
        raise Exception("There are no drink supplies left!")

    def _find_last_supplied_food(self):
        for i in range(len(self.supplies)-1 ,-1,-1):
            if isinstance(self.supplies[i], Food):
                return self.supplies.pop(i)
        raise Exception("There are no food supplies left!")












