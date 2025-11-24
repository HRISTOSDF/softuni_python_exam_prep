from project.products.base_product import BaseProduct


class Chair(BaseProduct):
    MATERIAL = "Wood"
    SUBTYPE = "Furniture"
    DISCOUNT = 10

    def __init__(self, model: str, price: float):
        super().__init__(model, price, self.MATERIAL, self.SUBTYPE)

    def discount(self):
        self.price *= 1 - (self.DISCOUNT / 100)

