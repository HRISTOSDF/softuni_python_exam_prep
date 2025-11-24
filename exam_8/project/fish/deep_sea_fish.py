from project.fish.base_fish import BaseFish


class DeepSeaFish(BaseFish):
    REQUIRED_TIME_TO_CATCH = 180

    def __init__(self, name: str, points: float):
        super().__init__(name, points, self.REQUIRED_TIME_TO_CATCH)

