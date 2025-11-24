import unittest

from project.horse_specification.appaloosa import Appaloosa



class TestAppaloosa(unittest.TestCase):
    def test_valid_initialization(self):
        horse = Appaloosa("Appy", 100)
        self.assertEqual(horse.name, "Appy")
        self.assertEqual(horse.speed, 100)
        self.assertFalse(horse.is_taken)

    def test_name_too_short(self):
        with self.assertRaises(ValueError) as ex:
            Appaloosa("Abc", 100)
        self.assertEqual(str(ex.exception), "Horse name Abc is less than 4 symbols!")

    def test_speed_too_high(self):
        with self.assertRaises(ValueError) as ex:
            Appaloosa("Storm", 130)
        self.assertEqual(str(ex.exception), "Horse speed is too high!")

    def test_train_does_not_exceed_max_speed(self):
        horse = Appaloosa("Appy", 119)
        horse.train()
        self.assertEqual(horse.speed, 120)

    def test_train_increases_speed_by_2(self):
        horse = Appaloosa("Appy", 110)
        horse.train()
        self.assertEqual(horse.speed, 112)
