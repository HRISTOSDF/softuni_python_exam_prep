from project.battleships.base_battleship import BaseBattleship
from project.battleships.royal_battleship import RoyalBattleship
from project.zones.base_zone import BaseZone


class PirateZone(BaseZone):
    INITIAL_VOLUME = 8

    def __init__(self, code: str):
        super().__init__(code, self.INITIAL_VOLUME)

    def zone_info(self)-> str:
        result = ["@Pirate Zone Statistics@"]
        result.append(f"Code: {self.code}; Volume: {self.volume}")
        royal_battleships_in_the_zone: list[BaseBattleship] = [s for s in self.ships if
                                                                isinstance(s, RoyalBattleship)]
        result.append(
            f"Battleships currently in the Pirate Zone: {len(self.ships)}, {len(royal_battleships_in_the_zone)} out of them are Royal Battleships.")
        ship_names = [ship.name for ship in self.get_ships()]
        if ship_names:
            result.append(f"#{', '.join(ship_names)}#")

        return "\n".join(result)

