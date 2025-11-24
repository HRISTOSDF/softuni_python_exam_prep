from project.battleships.base_battleship import BaseBattleship
from project.battleships.pirate_battleship import PirateBattleship
from project.battleships.royal_battleship import RoyalBattleship
from project.zones.base_zone import BaseZone
from project.zones.pirate_zone import PirateZone
from project.zones.royal_zone import RoyalZone


class BattleManager:
    VALID_ZONES = {"RoyalZone": RoyalZone,
                   "PirateZone": PirateZone}

    VALID_SHIP_TYPES = {"RoyalBattleship":RoyalBattleship,
                        "PirateBattleship": PirateBattleship}



    def __init__(self):
        self.zones: list[BaseZone] = []
        self.ships: list[BaseBattleship] = []

    @staticmethod
    def check_if_object_exist(collection, object_attribute, value):
        return next((o for o in collection if getattr(o, object_attribute) == value),None)

    def add_zone(self, zone_type: str, zone_code: str)->str:
        if zone_type not in self.VALID_ZONES:
            raise Exception("Invalid zone type!")
        if self.check_if_object_exist(self.zones, "code", zone_code):
            raise Exception("Zone already exists!")

        new_zone = self.VALID_ZONES[zone_type](zone_code)
        self.zones.append(new_zone)
        return f"A zone of type {zone_type} was successfully added."


    def add_battleship(self,ship_type: str, name: str, health: int, hit_strength: int)->str:
        if ship_type not in self.VALID_SHIP_TYPES:
            raise Exception(f"{ship_type} is an invalid type of ship!")
        new_ship = self.VALID_SHIP_TYPES[ship_type](name, health, hit_strength)
        self.ships.append(new_ship)
        return f"A new {ship_type} was successfully added."


    def add_ship_to_zone(self, zone: BaseZone, ship: BaseBattleship)-> str:
        if zone.volume == 0:
            return f"Zone {zone.code} does not allow more participants!"
        if ship.health <= 0:
            return f"Ship {ship.name} is considered sunk! Participation not allowed!"
        if not ship.is_available:
            return f"Ship {ship.name} is not available and could not participate!"
        ship_type = "Royal" if isinstance(ship, RoyalBattleship) else "Pirate"
        zone_type = "Royal" if isinstance(zone, RoyalZone) else "Pirate"
        if ship_type == zone_type:
            ship.is_attacking = True
        zone.ships.append(ship)
        ship.is_available = False
        zone.volume -= 1
        return f"Ship {ship.name} successfully participated in zone {zone.code}."


    def remove_battleship(self, ship_name: str)-> str:
        ship_to_remove: BaseBattleship = self.check_if_object_exist(self.ships, "name", ship_name)
        if ship_to_remove is None:
            return "No ship with this name!"
        if not ship_to_remove.is_available:
            return "The ship participates in zone battles! Removal is impossible!"
        self.ships.remove(ship_to_remove)
        return f"Successfully removed ship {ship_name}."


    def start_battle(self, zone: BaseZone):
        attacker_ship: BaseBattleship = next((ship for ship in zone.get_ships() if ship.is_attacking),None)
        defender_ship: BaseBattleship = next((ship for ship in zone.get_healthiest_ship() if not ship.is_attacking),None)

        if attacker_ship is None or defender_ship is None:
            return "Not enough participants. The battle is canceled."
        attacker_ship.attack()
        defender_ship.take_damage(attacker_ship)

        if defender_ship.health <= 0:
            zone.ships.remove(defender_ship)
            self.ships.remove(defender_ship)
            return f"{defender_ship.name} lost the battle and was sunk."

        if attacker_ship.ammunition <= 0:
            zone.ships.remove(attacker_ship)
            self.ships.remove(attacker_ship)
            return f"{attacker_ship.name} ran out of ammunition and leaves."

        return "Both ships survived the battle."

    def get_statistics(self):
        result = []

        available_ships = [ship.name for ship in self.ships if ship.is_available]
        result.append(f"Available Battleships: {len(available_ships)}")
        if available_ships:
            result.append(f"#{', '.join(available_ships)}#")
        result.append("***Zones Statistics:***")

        sorted_zones = sorted(self.zones, key= lambda z: z.code)
        result.append(f"Total Zones: {len(sorted_zones)}")

        for z in sorted_zones:
            result.append(z.zone_info())

        return "\n".join(result)































