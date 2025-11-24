from project.car.car import Car
from project.car.muscle_car import MuscleCar
from project.car.sports_car import SportsCar
from project.driver import Driver
from project.race import Race


class Controller:
    VALID_CAR_TYPES = {"MuscleCar": MuscleCar,
                       "SportsCar": SportsCar}


    def __init__(self):
        self.cars: list[Car] = []
        self.drivers: list[Driver] = []
        self.races: list[Race] = []

    def create_car(self,car_type: str, model: str, speed_limit: int):
        if car_type in self.VALID_CAR_TYPES:
            if self._find_car_by_model(model) is not None:
                raise Exception(f"Car {model} is already created!")

            new_car = self.VALID_CAR_TYPES[car_type](model, speed_limit)
            self.cars.append(new_car)
            return f"{car_type} {model} is created."

    def create_driver(self,driver_name: str):
        if self._find_driver_by_name(driver_name) is not None:
            raise Exception(f"Driver {driver_name} is already created!")
        new_driver = Driver(driver_name)
        self.drivers.append(new_driver)
        return f"Driver {driver_name} is created."


    def create_race(self, race_name: str):
        if self._find_race_by_name(race_name) is not None:
            raise Exception(f"Race {race_name} is already created!")
        new_race = Race(race_name)
        self.races.append(new_race)
        return f"Race {race_name} is created."


    def add_car_to_driver(self,driver_name: str, car_type: str):
        current_driver = self._find_driver_by_name(driver_name)
        if current_driver is None:
            raise Exception(f"Driver {driver_name} could not be found!")
        current_car = self._find_not_taken_car(car_type)
        if current_car is None:
            raise Exception(f"Car {car_type} could not be found!")
        if current_driver.has_car:
            old_car = current_driver.car
            current_driver.change_car(current_car)
            current_car.change_status()
            old_car.change_status()
            return f"Driver {driver_name} changed his car from {old_car.model} to {current_car.model}."
        current_driver.change_car(current_car)
        current_car.change_status()
        return f"Driver {driver_name} chose the car {current_car.model}."


    def add_driver_to_race(self, race_name: str, driver_name: str):
        race = self._find_race_by_name(race_name)
        if race is None:
            raise Exception(f"Race {race_name} could not be found!")
        driver = self._find_driver_by_name(driver_name)
        if driver is None:
            raise Exception(f"Driver {driver_name} could not be found!")
        if not driver.has_car:
            raise Exception(f"Driver {driver_name} could not participate in the race!")
        if race.check_driver_in_drivers(driver):
            return f"Driver {driver_name} is already added in {race_name} race."
        race.add_drivers(driver)
        return f"Driver {driver_name} added in {race_name} race."


    def start_race(self, race_name: str):
        result = []
        race = self._find_race_by_name(race_name)
        if race is None:
            raise Exception(f"Race {race_name} could not be found!")
        if not race.can_start_race:
            raise Exception(f"Race {race_name} cannot start with less than 3 participants!")
        winers = race.sort_cars_by_speed()[:3]
        for winer in winers:
            winer.increase_number_of_wins()
            result.append(f"Driver {winer.name} wins the {race_name} race with a speed of {winer.car.speed_limit}.")
        return f"\n".join(result)











    #helper methods
    def _find_not_taken_car(self,car_type):
        if car_type in self.VALID_CAR_TYPES:
            return next((car for car in reversed(self.cars) if isinstance(car, self.VALID_CAR_TYPES[car_type]) and not car.is_taken),None)

    def _find_car_by_model(self, car_model):
        return next((car for car in self.cars if car.model == car_model),None)


    def _find_driver_by_name(self, name):
        return next((driver for driver in self.drivers if driver.name == name),None)

    def _find_race_by_name(self,name):
        return next((r for r in self.races if r.name == name),None)

