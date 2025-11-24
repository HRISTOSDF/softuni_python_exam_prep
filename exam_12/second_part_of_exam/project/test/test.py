from project.tennis_player import TennisPlayer
from unittest import TestCase, main

class TennisPlayerTest(TestCase):
    def test_name_equal_len_raise(self):
        with self.assertRaises(ValueError) as e:
            TennisPlayer("Pi", 25, 0)
        self.assertEqual("Name should be more than 2 symbols!", str(e.exception))

    def test_name_lt_len_raise(self):
        with self.assertRaises(ValueError) as e:
            TennisPlayer("P", 25, 0)
        self.assertEqual("Name should be more than 2 symbols!", str(e.exception))


    def test_name_empty_string_raise(self):
        with self.assertRaises(ValueError) as e:
            TennisPlayer("", 25, 0)
        self.assertEqual("Name should be more than 2 symbols!", str(e.exception))

    def test_name_white_spaces_string_raise(self):
        with self.assertRaises(ValueError) as e:
            TennisPlayer(" ", 25, 0)
        self.assertEqual("Name should be more than 2 symbols!", str(e.exception))


    def test_less_age_raise(self):
        with self.assertRaises(ValueError) as e:
            TennisPlayer("Peter", 15, 0)
        self.assertEqual("Players must be at least 18 years of age!", str(e.exception))



    def test_init(self):
        player = TennisPlayer("Peter", 25, 0)
        self.assertEqual("Peter", player.name)
        self.assertEqual(25, player.age)
        self.assertEqual(0, player.points)
        self.assertEqual([], player.wins)


    def test_add_new_win_if_tournament_not_in_wins(self):
        player = TennisPlayer("Peter", 25, 0)
        player.add_new_win("Roland Garros")
        self.assertEqual(["Roland Garros"], player.wins)

    def test_add_new_win_if_tournament_not_in_wins_and_return_None(self):
        player = TennisPlayer("Peter", 25, 0)
        result = player.add_new_win("Roland Garros")
        self.assertEqual(None, result)

    def test_add_new_win_if_tournament_already_in_wins(self):
        player = TennisPlayer("Peter", 25, 0)
        player.wins= ["Roland Garros"]
        result = player.add_new_win("Roland Garros")
        self.assertEqual("Roland Garros has been already added to the list of wins!", result)

    def test__lt__with_less_points_then_other(self):
        player = TennisPlayer("Peter", 25, 10)
        player2 = TennisPlayer("John", 25, 30)
        result = player.__lt__(player2)
        self.assertEqual(f'John is a top seeded player and he/she is better than Peter', result)

    def test__lt__with_greater_points_then_other(self):
        player = TennisPlayer("Peter", 25, 30)
        player2 = TennisPlayer("John", 25, 10)
        result = player.__lt__(player2)
        self.assertEqual(f'Peter is a better player than John', result)

    def test__lt__with_eq_points_then_other(self):
        player = TennisPlayer("Peter", 25, 30)
        player2 = TennisPlayer("John", 25, 30)
        result = player.__lt__(player2)
        self.assertEqual(f'Peter is a better player than John', result)


    def test__str__(self):
        player = TennisPlayer("Peter", 25, 30)
        player.wins = ["Roland Garros", "Wimbledon"]
        result = player.__str__()
        self.assertEqual("Tennis Player: Peter\n" \
               f"Age: 25\n" \
               f"Points: 30.0\n" \
               f"Tournaments won: Roland Garros, Wimbledon", result)

    def test__str__zero_tournaments_won(self):
        player = TennisPlayer("Peter", 25, 30)
        result = player.__str__()
        self.assertEqual("Tennis Player: Peter\n" \
               f"Age: 25\n" \
               f"Points: 30.0\n" \
               f"Tournaments won: ", result)

if __name__=="__main__":
    main()
