import math

from project.software.software import Software


class LightSoftware(Software):
    SOFTWARE_TYPE = "Light"
    CHANGE_CAPACITY_CONSUMPTION= 1.5
    CHANGE_MEMORY_CONSUMPTION = 0.5

    def __init__(self, name: str, capacity_consumption: int, memory_consumption: int):
        super().__init__(name, self.SOFTWARE_TYPE,
                         math.floor(capacity_consumption * self.CHANGE_CAPACITY_CONSUMPTION),
                         math.floor(memory_consumption * self.CHANGE_MEMORY_CONSUMPTION))

