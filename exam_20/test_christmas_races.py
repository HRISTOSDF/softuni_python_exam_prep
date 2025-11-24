import unittest
from project.car.car import Car
from project.car.muscle_car import MuscleCar
from project.car.sports_car import SportsCar

class TestCar(unittest.TestCase):
    def test_car_init_sets_attributes_correctly(self):
        car = MuscleCar("ModelX", 150)
        self.assertEqual(car.model, "ModelX")
        self.assertEqual(car.speed_limit, 150)
        self.assertFalse(car.is_taken)

    def test_model_validation_raises_for_short_model(self):
        with self.assertRaises(ValueError) as context:
            SportsCar("ABC", 120)
        self.assertEqual(str(context.exception), "Model ABC is less than 4 symbols!")

    def test_speed_limit_muscle_car_within_bounds(self):
        car = MuscleCar("MuscleX", 300)
        self.assertEqual(car.speed_limit, 300)

    def test_speed_limit_muscle_car_above_max(self):
        car = MuscleCar("MuscleY", 400)  # max 400
        self.assertEqual(car.speed_limit, 400)

    def test_speed_limit_muscle_car_below_min(self):
        car = MuscleCar("MuscleZ", 250)  # min 250
        self.assertEqual(car.speed_limit, 250)

    def test_speed_limit_sports_car_within_bounds(self):
        car = SportsCar("SportX", 450)
        self.assertEqual(car.speed_limit, 450)

    def test_speed_limit_sports_car_above_max(self):
        car = SportsCar("SportY", 470)  # max 450
        self.assertEqual(car.speed_limit, 450)

    def test_speed_limit_sports_car_below_min(self):
        car = SportsCar("SportZ", 400)  # min 400
        self.assertEqual(car.speed_limit, 400)

    def test_change_status_toggles_is_taken(self):
        car = Car("ModelY", 150)
        self.assertFalse(car.is_taken)
        car.change_status()
        self.assertTrue(car.is_taken)
        car.change_status()
        self.assertFalse(car.is_taken)

if __name__ == "__main__":
    unittest.main()
