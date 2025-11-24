from project.robots.base_robot import BaseRobot
from project.robots.female_robot import FemaleRobot
from project.robots.male_robot import MaleRobot
from project.services.base_service import BaseService
from project.services.main_service import MainService
from project.services.secondary_service import SecondaryService


class RobotsManagingApp:
    VALID_SERVICE_TYPES = {"MainService": MainService,
                           "SecondaryService": SecondaryService}

    VALID_ROBOT_TYPES = {"MaleRobot": MaleRobot,
                         "FemaleRobot": FemaleRobot}

    MATCHING_ROBOT_AND_SERVICE_TYPES = {"MaleRobot": "MainService",
                                        "FemaleRobot": "SecondaryService"}

    def __init__(self):
        self.robots: list[BaseRobot] = []
        self.services: list[BaseService] = []



    def add_service(self, service_type: str, name: str)-> str:
        if service_type not in self.VALID_SERVICE_TYPES:
            raise Exception("Invalid service type!")
        new_service = self._create_service(service_type, name)
        self.services.append(new_service)
        return f"{service_type} is successfully added."

    def add_robot(self, robot_type: str, name: str, kind: str, price: float)->str:
        if robot_type not in self.VALID_ROBOT_TYPES:
            raise Exception("Invalid robot type!")
        new_robot = self._create_robot(robot_type, name, kind, price)
        self.robots.append(new_robot)
        return f"{robot_type} is successfully added."

    def add_robot_to_service(self,robot_name: str, service_name: str)->str:
        current_robot: BaseRobot = self._find_robot_by_name_from_collection(self.robots, robot_name)
        current_service: BaseService = self._find_service_by_name_from_collection(service_name)

        if current_service.__class__.__name__ != self.MATCHING_ROBOT_AND_SERVICE_TYPES[current_robot.__class__.__name__]:
            return "Unsuitable service."
        if current_service.capacity == len(current_service.robots):
            raise Exception("Not enough capacity for this robot!")
        self.robots.remove(current_robot)
        current_service.robots.append(current_robot)
        return f"Successfully added {robot_name} to {service_name}."

    def remove_robot_from_service(self,robot_name: str, service_name: str)->str:
        current_service: BaseService = self._find_service_by_name_from_collection(service_name)
        current_robot: BaseRobot = self._find_robot_by_name_from_collection(current_service.robots, robot_name)
        if current_robot is None:
            raise Exception("No such robot in this service!")
        current_service.robots.remove(current_robot)
        self.robots.append(current_robot)
        return f"Successfully removed {robot_name} from {service_name}."

    def feed_all_robots_from_service(self, service_name: str)-> str:
        current_service = self._find_service_by_name_from_collection(service_name)
        for robot in current_service.robots:
            robot.eating()
        return f"Robots fed: {len(current_service.robots)}."


    def service_price(self, service_name: str):
        current_service = self._find_service_by_name_from_collection(service_name)
        total_price = sum(robot.price for robot in current_service.robots)
        return f"The value of service {service_name} is {total_price:.2f}."

    def __str__(self):
        result = []
        for service in self.services:
            result.append(service.details())

        return "\n".join(result)


    #Helper Methods

    @staticmethod
    def _find_robot_by_name_from_collection(collection: list[BaseRobot], robot_name):
        return next((robot for robot in collection if robot.name == robot_name),None)

    def _find_service_by_name_from_collection(self, service_name):
        return next((service for service in self.services if service.name == service_name), None)

    def _create_robot(self, robot_type: str, name: str, kind: str, price: float):
        return self.VALID_ROBOT_TYPES[robot_type](name, kind, price)

    def _create_service(self, service_type, name: str):
        return self.VALID_SERVICE_TYPES[service_type](name)






















