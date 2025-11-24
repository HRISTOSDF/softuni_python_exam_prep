from project.band_members.musician import Musician


class Singer(Musician):
    ALLOWED_LEARNING_SKILLS = ["sing high pitch notes", "sing low pitch notes"]

    @property
    def allowed_learning_skills(self):
        return self.ALLOWED_LEARNING_SKILLS
