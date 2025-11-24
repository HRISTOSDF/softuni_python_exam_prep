from project.booths.booth import Booth


class PrivateBooth(Booth):
    PRICE_PER_PERSON = 3.5

    def __init__(self, booth_number: int, capacity: int):
        super().__init__(booth_number, capacity)

    @property
    def price_per_person(self):
        return self.PRICE_PER_PERSON

    def reserve(self,number_of_people: int)-> None:
        self.price_for_reservation = self.price_per_person * number_of_people
        self.reserve_booth()

