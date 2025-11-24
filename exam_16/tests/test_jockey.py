import unittest
from project.jockey import Jockey


class TestJockey(unittest.TestCase):
    def test_jockey_initialization_valid(self):
        jockey = Jockey("Ivan", 25)
        self.assertEqual(jockey.name, "Ivan")
        self.assertEqual(jockey.age, 25)
        self.assertIsNone(jockey.horse)

    def test_jockey_name_empty_string_raises(self):
        with self.assertRaises(ValueError) as ex:
            Jockey("   ", 22)
        self.assertEqual(str(ex.exception), "Name should contain at least one character!")

    def test_jockey_age_below_18_raises(self):
        with self.assertRaises(ValueError) as ex:
            Jockey("Ivan", 17)
        self.assertEqual(str(ex.exception), "Jockeys must be at least 18 to participate in the race!")
