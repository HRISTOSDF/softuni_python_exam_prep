from project.decoration.base_decoration import BaseDecoration


class Ornament(BaseDecoration):
    COMFORT = 1
    PRICE = 5

    def __init__(self):
        super().__init__(self.COMFORT, self.PRICE)

    @property
    def get_price(self):
        return self.price

    @property
    def get_comfort(self):
        return self.comfort



