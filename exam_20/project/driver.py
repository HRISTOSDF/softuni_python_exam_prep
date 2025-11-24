from project.car.car import Car


class Driver:
    def __init__(self, name: str, car: Car = None):
        self.name = name
        self.car = car
        self.number_of_wins: int = 0


    @property
    def has_car(self):
        return self.car is not None

        
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name should contain at least one character!")
        self.__name = value

    def change_car(self,new_car: Car):
        self.car = new_car

    def increase_number_of_wins(self):
        self.number_of_wins += 1