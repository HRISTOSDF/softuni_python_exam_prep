from project.clients.base_client import BaseClient


class RegularClient(BaseClient):
    DISCOUNT = 5
    MIN_ORDER_REQUIREMENT = 1

    def update_discount(self):
        if self.total_orders >= self.MIN_ORDER_REQUIREMENT:
            self.discount = self.DISCOUNT