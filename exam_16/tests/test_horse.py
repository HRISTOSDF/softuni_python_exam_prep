import unittest
from project.horse_specification.horse import Horse


class TestHorse(unittest.TestCase):
    def test_cannot_instantiate_base_class(self):
        with self.assertRaises(TypeError):
            Horse("Storm", 100)
