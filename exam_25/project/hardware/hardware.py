from project.software.express_software import ExpressSoftware
from project.software.light_software import LightSoftware
from project.software.software import Software


class Hardware:

    def __init__(self, name: str, hardware_type: str, capacity: int, memory: int):
        self.name = name
        self.hardware_type = hardware_type
        self.capacity = capacity
        self.memory = memory
        self.software_components: list[Software] = []

    def install(self, software: Software):
        if (not self.has_enough_capacity(software)) or (not self.has_enough_memory(software)):
            raise Exception("Software cannot be installed")
        self.software_components.append(software)

    def uninstall(self, software: Software):
        if software in self.software_components:
            self.software_components.remove(software)

    # Helper methods
    def has_enough_capacity(self, software: Software):
        return self.capacity >= software.capacity_consumption

    def has_enough_memory(self, software: Software):
        return self.memory >=  software.memory_consumption

    @property
    def software_components_installed_count(self):
        return len(self.software_components)

    @property
    def list_light_software_installed(self):
        return [s for s in self.software_components if s.software_type == "Light"]

    @property
    def list_express_software_installed(self):
        return [s for s in self.software_components if s.software_type == "Express"]

    @property
    def express_software_components(self):
        return len(self.list_express_software_installed)

    @property
    def light_software_components(self):
        return len(self.list_light_software_installed)

    @property
    def total_memory_consumption(self):
        return sum(h.memory_consumption for h in self.software_components)

    @property
    def total_capacity_consumption(self):
        return sum(h.capacity_consumption for h in self.software_components)

    @staticmethod
    def current_software_memory_consumption(current_software: list[ExpressSoftware | LightSoftware]):
        return sum(s.memory_consumption for s in current_software)

    @staticmethod
    def current_software_capacity_consumption(current_software: list[ExpressSoftware | LightSoftware]):
        return sum(s.capacity_consumption for s in current_software)

    def get_software_names(self):
        return list(s.name for s in self.software_components)
