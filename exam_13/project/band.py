from project.band_members.musician import Musician


class Band:
    MIN_MEMBERS_REQUIREMENT_TO_PLAY = ["Singer", "Guitarist", "Drummer"]

    def __init__(self, name: str):
        self.name = name
        self.members: list[Musician] = []

    @property
    def existing_band_skills(self):
        existing_skills = [skill for member_skill in self.members for skill in member_skill.skills]
        return existing_skills

    @property
    def is_band_member_equipped(self):
        existing_members = [member.__class__.__name__ for member in self.members]
        return all(required in existing_members for required in self.MIN_MEMBERS_REQUIREMENT_TO_PLAY)

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Band name should contain at least one character!")
        self.__name = value

    def add_member(self, musician: Musician):
        self.members.append(musician)

    def remove_members(self, musician: Musician):
        self.members.remove(musician)

    def __str__(self):
        return f"{self.name} with {len(self.members)} members."
