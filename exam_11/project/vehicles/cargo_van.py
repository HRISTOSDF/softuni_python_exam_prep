from project.vehicles.base_vehicle import BaseVehicle


class CargoVan(BaseVehicle):
    MAX_MILEAGE = 180.0
    ADDITIONAL_CONSUMPTION = 5

    def __init__(self, brand: str, model: str, license_plate_number: str):
        super().__init__(brand, model, license_plate_number, self.MAX_MILEAGE)


    def drive(self,mileage: float):
        self.battery_level -= self.mileage_ratio(mileage) + self.ADDITIONAL_CONSUMPTION