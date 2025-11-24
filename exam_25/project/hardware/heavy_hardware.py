import math

from project.hardware.hardware import Hardware


class HeavyHardware(Hardware):
    HARDWARE_TYPE = "Heavy"
    CHANGE_CAPACITY = 2
    MEMORY_ADJUST = 0.75


    def __init__(self, name: str, capacity: int, memory: int):
        super().__init__(name, self.HARDWARE_TYPE, capacity * self.CHANGE_CAPACITY, math.floor(memory * self.MEMORY_ADJUST))