import unittest
from project.horse_race_app import HorseRaceApp


class TestHorseRaceApp(unittest.TestCase):
    def setUp(self):
        self.app = HorseRaceApp()

    def test_add_horse_successfully(self):
        result = self.app.add_horse("Appaloosa", "Appy", 100)
        self.assertEqual(result, "Appaloosa horse Appy is added.")
        self.assertEqual(len(self.app.horses), 1)

    def test_add_existing_horse_raises(self):
        self.app.add_horse("Appaloosa", "Appy", 100)
        with self.assertRaises(Exception) as ex:
            self.app.add_horse("Appaloosa", "Appy", 110)
        self.assertEqual(str(ex.exception), "Horse Appy has been already added!")

    def test_add_invalid_type_horse_does_not_add(self):
        self.app.add_horse("InvalidType", "Test", 50)
        self.assertEqual(len(self.app.horses), 0)

    def test_add_jockey_successfully(self):
        result = self.app.add_jockey("Ivan", 30)
        self.assertEqual(result, "Jockey Ivan is added.")
        self.assertEqual(len(self.app.jockeys), 1)

    def test_add_existing_jockey_raises(self):
        self.app.add_jockey("Ivan", 30)
        with self.assertRaises(Exception) as ex:
            self.app.add_jockey("Ivan", 40)
        self.assertEqual(str(ex.exception), "Jockey Ivan has been already added!")

    def test_create_race_successfully(self):
        result = self.app.create_horse_race("Winter")
        self.assertEqual(result, "Race Winter is created.")
        self.assertEqual(len(self.app.horse_races), 1)

    def test_create_existing_race_raises(self):
        self.app.create_horse_race("Winter")
        with self.assertRaises(Exception) as ex:
            self.app.create_horse_race("Winter")
        self.assertEqual(str(ex.exception), "Race Winter has been already created!")

    def test_add_horse_to_jockey_successfully(self):
        self.app.add_horse("Appaloosa", "Appy", 100)
        self.app.add_jockey("Ivan", 30)
        result = self.app.add_horse_to_jockey("Ivan", "Appaloosa")
        self.assertEqual(result, "Jockey Ivan will ride the horse Appy.")

    def test_add_horse_to_nonexistent_jockey_raises(self):
        with self.assertRaises(Exception) as ex:
            self.app.add_horse_to_jockey("Ivan", "Appaloosa")
        self.assertEqual(str(ex.exception), "Jockey Ivan could not be found!")

    def test_add_horse_to_jockey_when_no_available_horse_raises(self):
        self.app.add_jockey("Ivan", 30)
        with self.assertRaises(Exception) as ex:
            self.app.add_horse_to_jockey("Ivan", "Appaloosa")
        self.assertEqual(str(ex.exception), "Horse breed Appaloosa could not be found!")

    def test_add_jockey_to_horse_race_successfully(self):
        self.app.add_horse("Appaloosa", "Appy", 100)
        self.app.add_jockey("Ivan", 30)
        self.app.create_horse_race("Winter")
        self.app.add_horse_to_jockey("Ivan", "Appaloosa")
        result = self.app.add_jockey_to_horse_race("Winter", "Ivan")
        self.assertEqual(result, "Jockey Ivan added to the Winter race.")

    def test_add_jockey_to_nonexistent_race_raises(self):
        self.app.add_jockey("Ivan", 30)
        with self.assertRaises(Exception) as ex:
            self.app.add_jockey_to_horse_race("Winter", "Ivan")
        self.assertEqual(str(ex.exception), "Race Winter could not be found!")

    def test_add_nonexistent_jockey_to_race_raises(self):
        self.app.create_horse_race("Winter")
        with self.assertRaises(Exception) as ex:
            self.app.add_jockey_to_horse_race("Winter", "Ivan")
        self.assertEqual(str(ex.exception), "Jockey Ivan could not be found!")

    def test_add_jockey_without_horse_raises(self):
        self.app.add_jockey("Ivan", 30)
        self.app.create_horse_race("Winter")
        with self.assertRaises(Exception) as ex:
            self.app.add_jockey_to_horse_race("Winter", "Ivan")
        self.assertEqual(str(ex.exception), "Jockey Ivan cannot race without a horse!")

    def test_start_race_successfully(self):
        self.app.add_horse("Appaloosa", "Appy", 100)
        self.app.add_horse("Thoroughbred", "Speedy", 140)
        self.app.add_jockey("Ivan", 30)
        self.app.add_jockey("Maria", 28)
        self.app.create_horse_race("Winter")
        self.app.add_horse_to_jockey("Ivan", "Appaloosa")
        self.app.add_horse_to_jockey("Maria", "Thoroughbred")
        self.app.add_jockey_to_horse_race("Winter", "Ivan")
        self.app.add_jockey_to_horse_race("Winter", "Maria")
        result = self.app.start_horse_race("Winter")
        self.assertEqual(result, "The winner of the Winter race, with a speed of 140km/h is Maria! Winner's horse: Speedy.")

    def test_start_race_with_less_than_two_participants_raises(self):
        self.app.add_horse("Appaloosa", "Appy", 100)
        self.app.add_jockey("Ivan", 30)
        self.app.create_horse_race("Winter")
        self.app.add_horse_to_jockey("Ivan", "Appaloosa")
        self.app.add_jockey_to_horse_race("Winter", "Ivan")
        with self.assertRaises(Exception) as ex:
            self.app.start_horse_race("Winter")
        self.assertEqual(str(ex.exception), "Horse race Winter needs at least two participants!")

    def test_start_nonexistent_race_raises(self):
        with self.assertRaises(Exception) as ex:
            self.app.start_horse_race("Autumn")
        self.assertEqual(str(ex.exception), "Race Autumn could not be found!")
