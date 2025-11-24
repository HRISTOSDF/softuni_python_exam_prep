from project.clients.base_client import BaseClient


class BusinessClient(BaseClient):
    DISCOUNT = 10
    MIN_ORDER_REQUIREMENT = 2

    def update_discount(self):
        if self.total_orders >= self.MIN_ORDER_REQUIREMENT:
            self.discount = self.DISCOUNT


