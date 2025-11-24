from project.hardware.hardware import Hardware
from project.hardware.heavy_hardware import HeavyHardware
from project.hardware.power_hardware import PowerHardware
from project.software.express_software import ExpressSoftware
from project.software.light_software import LightSoftware
from project.software.software import Software


class System:
    _hardware: list[Hardware] = []
    _software: list[Software] = []

    @staticmethod
    def register_power_hardware(name: str, capacity: int, memory: int):
        new_hardware = PowerHardware(name, capacity, memory)
        System._hardware.append(new_hardware)


    @staticmethod
    def register_heavy_hardware(name: str, capacity: int, memory: int):
        new_hardware = HeavyHardware(name, capacity, memory)
        System._hardware.append(new_hardware)


    @staticmethod
    def register_express_software(hardware_name: str, name: str, capacity_consumption: int, memory_consumption: int):
        hard_ware =  System._find_hardware_by_name(hardware_name)
        if hard_ware is None:
            return "Hardware does not exist"
        new_software = ExpressSoftware(name, capacity_consumption, memory_consumption)
        hard_ware.install(new_software)
        System._software.append(new_software)



    @staticmethod
    def register_light_software(hardware_name: str, name: str, capacity_consumption: int, memory_consumption: int):
        hard_ware =  System._find_hardware_by_name(hardware_name)
        if hard_ware is None:
            return "Hardware does not exist"
        new_software = LightSoftware(name, capacity_consumption, memory_consumption)
        hard_ware.install(new_software)
        System._software.append(new_software)

    @staticmethod
    def release_software_component(hardware_name: str, software_name: str):
        hard_ware = System._find_hardware_by_name(hardware_name)
        software = System.find_software_by_name(software_name)
        if hard_ware is None or software is None:
            return "Some of the components do not exist"
        hard_ware.uninstall(software)
        System._software.remove(software)


    @staticmethod
    def analyze():
        total_software_memory_consumption = 0
        total_hardware_memory = 0
        total_software_capacity_consumption = 0
        total_hardware_capacity = 0
        result = ["System Analysis",f"Hardware Components: {len(System._hardware)}", f"Software Components: {len(System._software)}",
                  ]
        for h in System._hardware:
            total_software_memory_consumption += h.total_memory_consumption
            total_software_capacity_consumption += h.total_capacity_consumption
            total_hardware_memory += h.memory
            total_hardware_capacity += h.capacity
        result.append(f"Total Operational Memory: {total_software_memory_consumption} / {total_hardware_memory}")
        result.append(f"Total Capacity Taken: {total_software_capacity_consumption} / {total_hardware_capacity}")

        return "\n".join(result)


    @staticmethod
    def system_split():
        result = []
        for h in System._hardware:
            result.append(f"Hardware Component - {h.name}")
            result.append(f"Express Software Components: {h.express_software_components}")
            result.append(f"Light Software Components: {h.light_software_components}")
            result.append(f"Memory Usage: {h.total_memory_consumption} / {h.memory}")
            result.append(f"Capacity Usage: {h.total_capacity_consumption} / {h.capacity}")
            result.append(f"Type: {h.hardware_type}")
            names = h.get_software_names()
            if names:
                result.append(f"Software Components: {', '.join(names)}")
            else:
                result.append(f"Software Components: None")

        return "\n".join(result)



    @staticmethod
    def _find_hardware_by_name( name):
        return next((h for h in System._hardware if h.name == name),None)

    @staticmethod
    def find_software_by_name(software_name):
        return next((s for s in System._software if s.name == software_name),None)
