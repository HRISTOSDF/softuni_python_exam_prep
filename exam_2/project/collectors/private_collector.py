from project.collectors.base_collector import BaseCollector


class PrivateCollector(BaseCollector):
    AVAILABLE_MONEY = 25000.0
    INITIAL_SPACE = 3000
    INCREASE_MONEY_INDEX = 5000.0

    def __init__(self, name: str):
        super().__init__(name, self.AVAILABLE_MONEY, self.INITIAL_SPACE)

    def increase_money(self):
        self.available_money += self.INCREASE_MONEY_INDEX

