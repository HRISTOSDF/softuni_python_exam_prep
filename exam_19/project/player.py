class Player:
    PLAYER_NAMES = []
    MIN_AGE_REQUIREMENT = 12
    DEFAULT_STAMINA = 100
    MIN_STAMINA_REQUIREMENT = 0

    def __init__(self,name: str, age: int, stamina: int = DEFAULT_STAMINA):
        self.name = name
        self.age = age
        self.stamina = stamina

    @property
    def index_of_reducing_stamina(self):
        return self.age * 2

    @property
    def player_force(self):
        return self.stamina * 0.5

    @property
    def can_participate_duel(self):
        return self.stamina > self.MIN_STAMINA_REQUIREMENT

    @property
    def need_sustenance(self):
        return self.stamina < self.DEFAULT_STAMINA

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        value = value.strip()
        self._validate_name(value)
        self._check_name_exist(value)
        self.__name = value
        self.PLAYER_NAMES.append(value)

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value < self.MIN_AGE_REQUIREMENT:
            raise ValueError("The player cannot be under 12 years old!")
        self.__age = value


    @property
    def stamina(self):
        return self.__stamina

    @stamina.setter
    def stamina(self, value):
        if not self.MIN_STAMINA_REQUIREMENT <= value <= self.DEFAULT_STAMINA:
            raise ValueError("Stamina not valid!")
        self.__stamina = value


    def increase_stamina(self,energy_amount):
        self.stamina = min(self.DEFAULT_STAMINA, self.stamina + energy_amount)

    def reduce_stamina(self, value):
        self.stamina = max(self.MIN_STAMINA_REQUIREMENT, self.stamina - value)


    # Helper methods
    @staticmethod
    def _validate_name(value:str):
        if not value:
            raise ValueError("Name not valid!")

    def _check_name_exist(self, value):
        if value in self.PLAYER_NAMES:
            raise Exception(f"Name {value} is already used!")



    def __str__(self):
        return f"Player: {self.name}, {self.age}, {self.stamina}, {self.need_sustenance}"