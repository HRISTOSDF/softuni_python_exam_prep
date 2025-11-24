from project.battleships.base_battleship import BaseBattleship


class PirateBattleship(BaseBattleship):
    INITIALLY_AMMUNITION = 80

    def __init__(self, name: str, health: int, hit_strength: int):
        super().__init__(name, health, hit_strength, self.INITIALLY_AMMUNITION)


    @property
    def ammunition_used_during_attack(self):
        return 10

    def attack(self)-> None:
        self.ammunition -= self.ammunition_used_during_attack
        if self.ammunition < 0:
            self.ammunition = 0

