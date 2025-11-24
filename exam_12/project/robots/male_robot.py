from project.robots.base_robot import BaseRobot


class MaleRobot(BaseRobot):
    FEMALE_WEIGHT = 9
    WEIGHT_GAIN_RATE = 3

    def __init__(self, name: str, kind: str, price: float):
        super().__init__(name, kind, price, self.FEMALE_WEIGHT)

    def eating(self):
        self.weight += self.WEIGHT_GAIN_RATE


