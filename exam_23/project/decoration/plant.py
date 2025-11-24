from project.decoration.base_decoration import BaseDecoration


class Plant(BaseDecoration):
    COMFORT = 5
    PRICE = 10

    def __init__(self):
        super().__init__(self.COMFORT, self.PRICE)

    @property
    def get_price(self):
        return self.price


    @property
    def get_comfort(self):
        return self.comfort




