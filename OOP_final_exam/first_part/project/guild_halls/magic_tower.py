from project.guild_halls.base_guild_hall import BaseGuildHall


class MagicTower(BaseGuildHall):
    MAX_MEMBER_COUNT = 4
    AMOUNT_OF_GOLD = 2

    def __init__(self, alias: str):
        super().__init__(alias)

    @property
    def max_member_count(self):
        return self.MAX_MEMBER_COUNT

    def increase_gold(self,min_skill_level_value: int):
        mages = self._search_member_by_level_skills_role(min_skill_level_value, "Mage")
        for m in mages:
            m.gold *= self.AMOUNT_OF_GOLD




















