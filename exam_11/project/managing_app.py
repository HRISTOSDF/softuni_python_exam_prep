from project.route import Route
from project.user import User
from project.vehicles.base_vehicle import BaseVehicle
from project.vehicles.cargo_van import CargoVan
from project.vehicles.passenger_car import PassengerCar


class ManagingApp:
    VALID_VEHICLE_TYPES ={"PassengerCar": PassengerCar,
                          "CargoVan": CargoVan}

    def __init__(self):
        self.users: list[User] = []
        self.vehicles: list[BaseVehicle] = []
        self.routes: list[Route] = []

    def register_user(self,first_name: str, last_name: str, driving_license_number: str):
        if self._find_user_by_driving_license_number(driving_license_number) is not None:
            return f"{driving_license_number} has already been registered to our platform."
        new_user = User(first_name, last_name, driving_license_number)
        self.users.append(new_user)
        return f"{first_name} {last_name} was successfully registered under DLN-{driving_license_number}"

    def upload_vehicle(self,vehicle_type: str, brand: str, model: str, license_plate_number: str):
        if vehicle_type not in self.VALID_VEHICLE_TYPES:
            return f"Vehicle type {vehicle_type} is inaccessible."
        if self._find_vehicle_by_license_plate_number(license_plate_number) is not None:
            return f"{license_plate_number} belongs to another vehicle."
        new_vehicle = self.VALID_VEHICLE_TYPES[vehicle_type](brand, model, license_plate_number)
        self.vehicles.append(new_vehicle)
        return f"{brand} {model} was successfully uploaded with LPN-{license_plate_number}."


    def allow_route(self,start_point: str, end_point: str, length: float):
        route = self._find_route_by_points(start_point, end_point)
        if route is not None and route.length == length:
            return f"{start_point}/{end_point} - {length} km had already been added to our platform."
        if route is not None and route.length < length:
            return f"{start_point}/{end_point} shorter route had already been added to our platform."
        if route is not None and route.length > length:
            route.change_route_status()
        new_route = Route(start_point,end_point,length,self._route_id())
        self.routes.append(new_route)
        return f"{start_point}/{end_point} - {length} km is unlocked and available to use."


    def make_trip(self, driving_license_number: str, license_plate_number: str, route_id: int,  is_accident_happened: bool):
        user = self._find_user_by_driving_license_number(driving_license_number)
        car = self._find_vehicle_by_license_plate_number(license_plate_number)
        route = self._find_route_by_id(route_id)
        if user.is_blocked:
            return f"User {driving_license_number} is blocked in the platform! This trip is not allowed."
        if car.is_damaged:
            return f"Vehicle {license_plate_number} is damaged! This trip is not allowed."
        if route.is_locked:
            return f"Route {route_id} is locked! This trip is not allowed."
        car.drive(route.length)
        if is_accident_happened:
            car.change_status()
            user.decrease_rating()
        else:
            user.increase_rating()
        return str(car)


    def repair_vehicles(self, count: int):
        sorted_damaged_vehicles = sorted(self._select_damaged_vehicles(), key= lambda v: (v.brand, v.model))[:count]
        for c in sorted_damaged_vehicles:
            c.change_status()
            c.recharge()
        return f"{len(sorted_damaged_vehicles)} vehicles were successfully repaired!"

    def users_report(self):
        result = ["*** E-Drive-Rent ***"]
        for u in sorted(self.users,key=lambda user: -user.rating):
            result.append(str(u))
        return "\n".join(result)



    def _find_route_by_points(self,start_point, end_point):
        return next((r for r in self.routes if r.start_point == start_point and r.end_point == end_point),None)

    def _find_route_by_id(self,route_id):
        return next((r for r in self.routes if r.route_id == route_id),None)

    def _route_id(self):
        return len(self.routes) + 1

    def _find_user_by_driving_license_number(self,license_number):
        return next((u for u in self.users if u.driving_license_number == license_number),None)

    def _find_vehicle_by_license_plate_number(self, plate_number):
        return next((p for p in self.vehicles if p.license_plate_number == plate_number),None)

    def _select_damaged_vehicles(self):
        return [v for v in self.vehicles if v.is_damaged]














