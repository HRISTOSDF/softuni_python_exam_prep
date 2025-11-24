from project.toy_store import ToyStore

from unittest import TestCase, main

class ToyStoreTest(TestCase):
    def test_init(self):
        self.toy = ToyStore()
        self.assertEqual({
            "A": None,
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }, self.toy.toy_shelf)

    def test_add_toy_if_shelf_not_in_keys_raise(self):
        self.toy = ToyStore()
        with self.assertRaises(Exception) as e:
            self.toy.add_toy("H","Truck")
        self.assertEqual("Shelf doesn't exist!", str(e.exception))
        self.assertEqual({
            "A": None,
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }, self.toy.toy_shelf)

    def test_add_toy_existing_toy_name_raise(self):
        self.toy = ToyStore()
        self.toy.toy_shelf = {
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }
        with self.assertRaises(Exception) as e:
            self.toy.add_toy("A", "Truck")
        self.assertEqual("Toy is already in shelf!", str(e.exception))
        self.assertEqual({
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }, self.toy.toy_shelf)

    def test_add_toy_key_is_not_None_raise(self):
        self.toy = ToyStore()
        self.toy.toy_shelf = {
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }
        with self.assertRaises(Exception) as e:
            self.toy.add_toy("A", "Doll")
        self.assertEqual("Shelf is already taken!", str(e.exception))
        self.assertEqual({
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }, self.toy.toy_shelf)



    def test_add_toy_valid_data(self):
        self.toy = ToyStore()
        result = self.toy.add_toy("A", "Truck")
        self.assertEqual(f"Toy:Truck placed successfully!", result)
        self.assertEqual({
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        },self.toy.toy_shelf)


    def test_remove_toy_invalid_key_raise(self):
        self.toy = ToyStore()
        with self.assertRaises(Exception) as e:
            self.toy.remove_toy("H", "Truck")
        self.assertEqual("Shelf doesn't exist!",str(e.exception))

    def test_remove_toy_invalid_name_raise(self):
        self.toy = ToyStore()
        self.toy.toy_shelf = {
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }
        with self.assertRaises(Exception) as e:
            self.toy.remove_toy("A", "Doll")
        self.assertEqual("Toy in that shelf doesn't exists!", str(e.exception))


    def test_remove_toy_valid_params(self):
        self.toy = ToyStore()
        self.toy.toy_shelf = {
            "A": "Truck",
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }
        result = self.toy.remove_toy("A", "Truck")
        self.assertEqual(f"Remove toy:Truck successfully!", result)
        self.assertEqual({
            "A": None,
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }, self.toy.toy_shelf)



if __name__=="__main__":
    main()