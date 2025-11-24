from project.controller import Controller

controller = Controller()

# Валидни аквариуми
print(controller.add_aquarium("FreshwaterAquarium", "Aqua1"))  # Successfully added FreshwaterAquarium.
print(controller.add_aquarium("SaltwaterAquarium", "Aqua2"))   # Successfully added SaltwaterAquarium.

# Невалиден тип
print(controller.add_aquarium("BrackishAquarium", "Aqua3"))    # Invalid aquarium type.

# Валидни декорации
print(controller.add_decoration("Ornament"))  # Successfully added Ornament.
print(controller.add_decoration("Plant"))     # Successfully added Plant.

# Невалиден тип декорация
print(controller.add_decoration("Rock"))      # Invalid decoration type.

# Съществуваща декорация и аквариум
print(controller.insert_decoration("Aqua1", "Ornament"))  # Successfully added Ornament to Aqua1.

# Декорация, която не съществува
print(controller.insert_decoration("Aqua1", "Rock"))      # There isn't a decoration of type Rock.

# Аквариум, който не съществува
print(controller.insert_decoration("Aqua3", "Plant"))     # няма ефект, тъй като _find_aquarium_by_name ще върне None

# Валидна риба и подходящ аквариум
print(controller.add_fish("Aqua1", "FreshwaterFish", "Nemo", "Clownfish", 15.0))
# Очаква се да се добави успешно

# Невалиден тип риба
print(controller.add_fish("Aqua1", "SaltClown", "Dory", "Blue Tang", 20.0))
# There isn't a fish of type SaltClown.

# Добавяне на морска риба в сладководен аквариум (ако логиката го проверява)
print(controller.add_fish("Aqua1", "SaltwaterFish", "Marlin", "Clownfish", 18.0))

print(controller.feed_fish("Aqua1"))  # Fish fed: X (X е броят на рибите в аквариума)

print(controller.report())
# Извежда информация за всички аквариуми, включително риби, декорации и комфорт

