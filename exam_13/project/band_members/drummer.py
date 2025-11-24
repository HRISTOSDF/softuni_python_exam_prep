from project.band_members.musician import Musician


class Drummer(Musician):
    ALLOWED_LEARNING_SKILLS = ["play the drums with drumsticks", "play the drums with drum brushes", "read sheet music"]

    @property
    def allowed_learning_skills(self):
        return self.ALLOWED_LEARNING_SKILLS
