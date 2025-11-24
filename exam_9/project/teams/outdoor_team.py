from project.teams.base_team import BaseTeam


class OutdoorTeam(BaseTeam):
    INITIAL_BUDGET = 1000.0
    WIN_COEFFICIENT = 115

    def __init__(self, name: str, country: str, advantage: int):
        super().__init__(name, country, advantage, self.INITIAL_BUDGET)


    def win(self):
        self.advantage += self.WIN_COEFFICIENT
        self.wins += 1