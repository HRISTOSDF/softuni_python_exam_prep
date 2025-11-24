import unittest
from project.horse_race import HorseRace


class TestHorseRace(unittest.TestCase):
    def test_valid_race_type(self):
        race = HorseRace("Winter")
        self.assertEqual(race.race_type, "Winter")
        self.assertEqual(race.jockeys, [])

    def test_invalid_race_type_raises(self):
        with self.assertRaises(ValueError) as ex:
            HorseRace("Rain")
        self.assertEqual(str(ex.exception), "Race type does not exist!")
