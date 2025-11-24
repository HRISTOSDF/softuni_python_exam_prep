from project.legendary_item import LegendaryItem

from unittest import TestCase, main

class LegendaryItemTest(TestCase):
    def test_identifier_raise_contains_other_simbols(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("123#$", 100, 90, 300)
        self.assertEqual("Identifier can only contain letters, digits, or hyphens!", str(e.exception))

    def test_identifier_raise_invalid_len(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("Tes", 100, 90, 300)
        self.assertEqual("Identifier must be at least 4 characters long!", str(e.exception))

    def test_power_raise(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("Test1", -1, 90, 300)
        self.assertEqual("Power must be a non-negative integer!", str(e.exception))

    def test_durability_lt_1(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("Test1", 100, 0, 300)
        self.assertEqual("Durability must be between 1 and 100 inclusive!", str(e.exception))

    def test_durability_gt_100(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("Test1", 100, 101, 300)
        self.assertEqual("Durability must be between 1 and 100 inclusive!", str(e.exception))

    def test_price_zero_raise(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("Test1", 100, 90, 0)
        self.assertEqual("Price must be a multiple of 10 and not 0!", str(e.exception))

    def test_price_not_multiple_of_ten_raise(self):
        with self.assertRaises(ValueError) as e:
            LegendaryItem("Test1", 100, 90, 15)
        self.assertEqual("Price must be a multiple of 10 and not 0!", str(e.exception))


    def test_init(self):
        legend = LegendaryItem("Test1", 100, 90, 100)
        self.assertEqual("Test1", legend.identifier)
        self.assertEqual(100, legend.power)
        self.assertEqual(90, legend.durability)
        self.assertEqual(100,legend.price)

    def test_is_precious_property_greater_power(self):
        legend = LegendaryItem("Test1", 100, 90, 100)
        result = legend.is_precious
        self.assertTrue(result)

    def test_is_precious_property_eq_power(self):
        legend = LegendaryItem("Test1", 50, 90, 100)
        result = legend.is_precious
        self.assertTrue(result)

    def test_is_precious_property_less_power_return_false(self):
        legend = LegendaryItem("Test1", 40, 90, 100)
        result = legend.is_precious
        self.assertFalse(result)

    def test_enhance(self):
        legend = LegendaryItem("Test1", 50, 90, 100)
        legend.enhance()
        self.assertEqual(100, legend.power)
        self.assertEqual(110, legend.price)
        self.assertEqual(100, legend.durability)

    def test__durability_enhance(self):
        legend = LegendaryItem("Test1", 50, 100, 100)
        legend.enhance()
        self.assertEqual(100, legend.power)
        self.assertEqual(110, legend.price)
        self.assertEqual(100, legend.durability)

    def test__durability_with_50(self):
        legend = LegendaryItem("Test1", 50, 50, 100)
        legend.enhance()
        self.assertEqual(100, legend.power)
        self.assertEqual(110, legend.price)
        self.assertEqual(60, legend.durability)

    def test_evaluate(self):
        legend = LegendaryItem("Test1", 50, 70, 100)
        result = legend.evaluate(30)
        self.assertEqual(f"Test1 is eligible.", result)

    def test_evaluate_eq_durability(self):
        legend = LegendaryItem("Test1", 50, 50, 100)
        result = legend.evaluate(50)
        self.assertEqual(f"Test1 is eligible.", result)

    def test_evaluate_durability_is_les_then_min_durability(self):
        legend = LegendaryItem("Test1", 50, 60, 100)
        result = legend.evaluate(70)
        self.assertEqual("Item not eligible.", result)


    def test_evaluate_durability_is_bigger_then_min_durability_item_not_is_precious(self):
        legend = LegendaryItem("Test1", 40, 80, 100)
        result = legend.evaluate(20)
        self.assertEqual("Item not eligible.", result)

if __name__=="__main__":
    main()


