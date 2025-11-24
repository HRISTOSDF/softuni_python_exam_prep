from project.battleships.base_battleship import BaseBattleship
from project.battleships.pirate_battleship import PirateBattleship
from project.zones.base_zone import BaseZone


class RoyalZone(BaseZone):
    INITIAL_VOLUME = 10
    def __init__(self, code: str):
        super().__init__(code, self.INITIAL_VOLUME)

    def zone_info(self)-> str:
        result = ["@Royal Zone Statistics@"]
        result.append(f"Code: {self.code}; Volume: {self.volume}")
        pirate_battleships_in_the_zone: list[BaseBattleship] = [s for s in self.ships if isinstance(s, PirateBattleship)]
        result.append(f"Battleships currently in the Royal Zone: {len(self.ships)}, {len(pirate_battleships_in_the_zone)} out of them are Pirate Battleships.")
        ship_names = [ship.name for ship in self.get_ships()]
        if ship_names:
            result.append(f"#{', '.join(ship_names)}#")

        return "\n".join(result)


