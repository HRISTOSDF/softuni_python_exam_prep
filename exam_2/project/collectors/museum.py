from project.collectors.base_collector import BaseCollector


class Museum(BaseCollector):
    AVAILABLE_MONEY = 15000.0
    INITIAL_SPACE = 2000
    INCREASE_MONEY_INDEX = 1000.0

    def __init__(self, name: str):
        super().__init__(name, self.AVAILABLE_MONEY, self.INITIAL_SPACE)

    def increase_money(self):
        self.available_money += self.INCREASE_MONEY_INDEX

