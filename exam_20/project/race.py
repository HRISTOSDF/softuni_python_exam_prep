from project.driver import Driver


class Race:
    MIN_DRIVERS_COUNT_TO_START_RACE = 3

    def __init__(self, name: str):
        self.name = name
        self.drivers: list[Driver] = []

    @property
    def number_of_drivers(self):
        return len(self.drivers)

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be an empty string!")
        self.__name = value

    @property
    def can_start_race(self):
        return self.number_of_drivers >= self.MIN_DRIVERS_COUNT_TO_START_RACE

    def sort_cars_by_speed(self):
        return sorted(self.drivers, key= lambda driver: - driver.car.speed_limit)




    #helper methods
    def check_driver_in_drivers(self, driver: Driver):
        return driver in self.drivers

    def add_drivers(self, driver: Driver):
        self.drivers.append(driver)

