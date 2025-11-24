from project.bakery import Bakery

bakery = Bakery("Test")
print(bakery.add_food("Bread", "Star", 3.2))
print(bakery.add_food("Bread", "Star1", 3.0))
print(bakery.add_food("Bread", "Star2", 3.2))
print(bakery.add_table("InsideTable", 2, 5))
print(bakery.order_food(2, "Star","Star1","Star2","white bread"))

