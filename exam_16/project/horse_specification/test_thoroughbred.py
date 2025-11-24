import unittest

from project.horse_specification.thoroughbred import Thoroughbred


class TestThoroughbred(unittest.TestCase):
    def test_valid_initialization(self):
        horse = Thoroughbred("Speedy", 130)
        self.assertEqual(horse.name, "Speedy")
        self.assertEqual(horse.speed, 130)
        self.assertFalse(horse.is_taken)

    def test_train_increases_speed_by_3(self):
        horse = Thoroughbred("Flash", 135)
        horse.train()
        self.assertEqual(horse.speed, 138)

    def test_train_caps_at_max(self):
        horse = Thoroughbred("Bolt", 139)
        horse.train()
        self.assertEqual(horse.speed, 140)
