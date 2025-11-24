from abc import ABC, abstractmethod

from project.robots.base_robot import BaseRobot


class BaseService(ABC):
    MIN_REQUIRED_CAPACITY = 0
    SERVICE_TYPE_MAPPER = {"MainService" : "Main",
                     "SecondaryService" : "Secondary"}

    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.robots: list[BaseRobot] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Service name cannot be empty!")
        self.__name = value
        
        
    @property
    def capacity(self):
        return self.__capacity
    
    @capacity.setter
    def capacity(self, value):
        if value <= self.MIN_REQUIRED_CAPACITY:
            raise ValueError("Service capacity cannot be less than or equal to 0!")
        self.__capacity = value



    def details(self):
        service_type = self.SERVICE_TYPE_MAPPER[self.__class__.__name__]
        result = [f"{self.name} {service_type} Service:"]

        robot_names = self._filter_all_robots_by_name()
        if robot_names:
            result.append(f"Robots: {' '.join(robot_names)}")
        else:
            result.append(f"Robots: none")

        return '\n'.join(result)


    def _filter_all_robots_by_name(self):
        return [r.name for r in self.robots]















    