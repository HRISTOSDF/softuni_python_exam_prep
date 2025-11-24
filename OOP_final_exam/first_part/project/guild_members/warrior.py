from project.guild_members.base_guild_member import BaseGuildMember


class Warrior(BaseGuildMember):
    ROLE = "Warrior"
    INITIAL_SKILL_LEVEL = 2
    LEVEL_INCREASE_STEP = 2

    def __init__(self, tag: str, gold: int):
        super().__init__(tag, gold, self.ROLE, self.INITIAL_SKILL_LEVEL)


    def practice(self):
        self.skill_level = min(self.MAX_SKILL_LEVEL, self.skill_level + self.LEVEL_INCREASE_STEP)











