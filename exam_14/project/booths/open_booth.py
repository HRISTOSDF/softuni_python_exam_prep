from project.booths.booth import Booth


class OpenBooth(Booth):
    PRICE_PER_PERSON = 2.5

    @property
    def price_per_person(self):
        return self.PRICE_PER_PERSON

    def __init__(self, booth_number: int, capacity: int):
        super().__init__(booth_number, capacity)



    def reserve(self,number_of_people: int)-> None:
        self.price_for_reservation = self.price_per_person * number_of_people
        self.reserve_booth()


