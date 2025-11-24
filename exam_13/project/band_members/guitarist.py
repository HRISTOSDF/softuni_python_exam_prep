from project.band_members.musician import Musician


class Guitarist(Musician):
    ALLOWED_LEARNING_SKILLS = ["play metal", "play rock", "play jazz"]

    @property
    def allowed_learning_skills(self):
        return self.ALLOWED_LEARNING_SKILLS
