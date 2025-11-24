class Planet:
    def __init__(self,name: str):
        self.name = name
        self.items: list[str] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Planet name cannot be empty string or whitespace!")
        self.__name = value


    def add_items(self, current_items: str):
        self.items.extend(current_items.split(", "))