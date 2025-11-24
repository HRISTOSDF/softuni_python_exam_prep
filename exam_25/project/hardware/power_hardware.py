import math

from project.hardware.hardware import Hardware


class PowerHardware(Hardware):
    HARDWARE_TYPE = "Power"
    CHANGE_CAPACITY = 0.25
    MEMORY_ADJUST = 1.75


    def __init__(self, name: str, capacity: int, memory: int):
        super().__init__(name, self.HARDWARE_TYPE, math.floor(capacity * self.CHANGE_CAPACITY), math.floor(memory * self.MEMORY_ADJUST))