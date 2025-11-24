from project.astronaut.astronaut import Astronaut


class Biologist(Astronaut):
    INITIAL_OXYGEN_AMOUNT = 70

    def __init__(self, name: str):
        super().__init__(name, self.INITIAL_OXYGEN_AMOUNT)

    @property
    def breathe_amount(self):
        return 5
