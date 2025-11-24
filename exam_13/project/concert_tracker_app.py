from project.band import Band
from project.band_members.drummer import Drummer
from project.band_members.guitarist import Guitarist
from project.band_members.musician import Musician
from project.band_members.singer import Singer
from project.concert import Concert


class ConcertTrackerApp:
    VALID_MUSICIAN_TYPES = {"Guitarist": Guitarist,
                            "Drummer": Drummer,
                            "Singer": Singer}

    GENRE_REQUIREMENTS = {"Metal": ["play the drums with drumsticks", "sing low pitch notes", "play metal"],
                          "Rock": ["play the drums with drumsticks", "sing high pitch notes", "play rock"],
                          "Jazz": ["play the drums with drum brushes", "sing high pitch notes", "sing low pitch notes",
                                   "play jazz"]}

    def __init__(self):
        self.bands: list[Band] = []
        self.musicians: list[Musician] = []
        self.concerts: list[Concert] = []

    def create_musician(self, musician_type: str, name: str, age: int):
        if musician_type not in self.VALID_MUSICIAN_TYPES:
            raise ValueError("Invalid musician type!")
        if self._search_musician_in_collection(self.musicians, name) is not None:
            raise Exception(f"{name} is already a musician!")
        new_musician = self._create_musician_object(musician_type, name, age)
        self.musicians.append(new_musician)
        return f"{name} is now a {musician_type}."

    def create_band(self, name: str):
        if self._search_band_by_name(name) is not None:
            raise Exception(f"{name} band is already created!")
        new_band = self._create_band_object(name)
        self.bands.append(new_band)
        return f"{name} was created."

    def create_concert(self, genre: str, audience: int, ticket_price: float, expenses: float, place: str):
        current_concert = self._search_concert_by_place(place)
        if current_concert is not None:
            raise Exception(f"{place} is already registered for {current_concert.genre} concert!")
        new_concert = self._create_concert_object(genre, audience, ticket_price, expenses, place)
        self.concerts.append(new_concert)
        return f"{new_concert.genre} concert in {new_concert.place} was added."

    def add_musician_to_band(self, musician_name: str, band_name: str):
        musician = self._search_musician_in_collection(self.musicians, musician_name)
        if musician is None:
            raise Exception(f"{musician_name} isn't a musician!")
        band = self._search_band_by_name(band_name)
        if band is None:
            raise Exception(f"{band_name} isn't a band!")
        band.add_member(musician)
        return f"{musician_name} was added to {band_name}."

    def remove_musician_from_band(self, musician_name: str, band_name: str):
        band = self._search_band_by_name(band_name)
        if band is None:
            raise Exception(f"{band_name} isn't a band!")
        musician = self._search_musician_in_collection(band.members, musician_name)
        if musician is None:
            raise Exception(f"{musician_name} isn't a member of {band_name}!")

        band.remove_members(musician)
        return f"{musician_name} was removed from {band_name}."

    def start_concert(self, concert_place: str, band_name: str):
        band = self._search_band_by_name(band_name)
        concert = self._search_concert_by_place(concert_place)
        if not band.is_band_member_equipped:
            raise Exception(f"{band_name} can't start the concert because it doesn't have enough members!")
        existing_band_skills = band.existing_band_skills
        if not all(skill in existing_band_skills for skill in self.GENRE_REQUIREMENTS[concert.genre]):
            raise Exception(f"The {band_name} band is not ready to play at the concert!")
        profit = concert.concert_profit
        return f"{band_name} gained {profit:.2f}$ from the {concert.genre} concert in {concert_place}."

    # Helper Methods
    # @staticmethod
    # def _calculate_profit(concert: Concert):
    #     return concert.audience * concert.ticket_price - concert.expenses

    def _search_concert_by_place(self, place):
        return next((concert for concert in self.concerts if concert.place == place), None)

    def _search_band_by_name(self, name):
        return next((band for band in self.bands if band.name == name), None)

    def _create_musician_object(self, musician_type, name, age):
        return self.VALID_MUSICIAN_TYPES[musician_type](name, age)

    @staticmethod
    def _create_concert_object(genre: str, audience: int, ticket_price: float, expenses: float, place: str):
        return Concert(genre, audience, ticket_price, expenses, place)

    @staticmethod
    def _create_band_object(name):
        return Band(name)

    @staticmethod
    def _search_musician_in_collection(collection: list[Musician], name):
        return next((musician for musician in collection if musician.name == name), None)
