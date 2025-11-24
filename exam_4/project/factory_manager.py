from project.products.base_product import BaseProduct
from project.products.chair import Chair
from project.products.hobby_horse import HobbyHorse
from project.stores.base_store import BaseStore
from project.stores.furniture_store import FurnitureStore
from project.stores.toy_store import ToyStore


class FactoryManager:
    VALID_PRODUCT_TYPES = {"Chair": Chair,
                           "HobbyHorse": HobbyHorse}
    VALID_STORE_TYPES = {"FurnitureStore": FurnitureStore,
                         "ToyStore": ToyStore}


    def __init__(self, name: str):
        self.name = name
        self.income: float = 0.0
        self.products: list[BaseProduct] = []
        self.stores: list[BaseStore] = []

    def produce_item(self,product_type: str, model: str, price: float):
        if product_type not in self.VALID_PRODUCT_TYPES:
            raise Exception("Invalid product type!")
        new_product = self.VALID_PRODUCT_TYPES[product_type](model, price)
        self.products.append(new_product)
        return f"A product of sub-type {new_product.sub_type} was produced."


    def register_new_store(self,store_type: str, name: str, location: str):
        if store_type not in self.VALID_STORE_TYPES:
            raise  Exception(f"{store_type} is an invalid type of store!")
        new_store = self.VALID_STORE_TYPES[store_type](name, location)
        self.stores.append(new_store)
        return f"A new {store_type} was successfully registered."


    def sell_products_to_store(self,store: BaseStore, *products: BaseProduct):
        suitable_products = [p for p in products if p.sub_type == store.__str__()]
        if store.capacity - len(suitable_products) < 0:
            return f"Store {store.name} has no capacity for this purchase."
        if not suitable_products:
            return "Products do not match in type. Nothing sold."
        for product in suitable_products:
            store.add_product(product)
            self.products.remove(product)
        store.decrease_capacity(len(suitable_products))
        self.income += self.sum_product_price(suitable_products)
        return f"Store {store.name} successfully purchased {len(suitable_products)} items."


    def unregister_store(self,store_name: str):
        store_to_remove = self._find_store_by_name(store_name)
        if store_to_remove is None:
            raise Exception("No such store!")
        if store_to_remove.has_products:
            return "The store is still having products in stock! Unregistering is inadvisable."
        self.stores.remove(store_to_remove)
        return f"Successfully unregistered store {store_name}, location: {store_to_remove.location}."


    def discount_products(self,product_model: str):
        products = [p for p in self.products if p.model == product_model]
        for pr in products:
            pr.discount()
        return f"Discount applied to {len(products)} products with model: {product_model}"

    def request_store_stats(self, store_name: str):
        store = self._find_store_by_name(store_name)
        if store is None:
            return "There is no store registered under this name!"
        return store.store_stats()

    def statistics(self):
        product_by_models = {}
        total_product_price = self._count_total_product_price()
        result = [f"Factory: {self.name}",
                  f"Income: {self.income:.2f}",
                  "***Products Statistics***",
                  f"Unsold Products: {len(self.products)}. Total net price: {total_product_price:.2f}"]

        for p in self.products:
            product_by_models[p.model] = product_by_models.get(p.model, 0)+ 1
        for model, count in sorted(product_by_models.items()):
            result.append(f"{model}: {count}")

        result.append(f"***Partner Stores: {len(self.stores)}***")
        for s in sorted(self.stores, key= lambda s: s.name):
            result.append(s.name)

        return "\n".join(result)



    @staticmethod
    def sum_product_price(products: list[BaseProduct]):
        return sum(p.price for p in products)

    def _find_store_by_name(self, name):
        return next((s for s in self.stores if name == s.name),None)


    def _count_total_product_price(self):
        return sum([p.price for p in self.products])











