from project.guild_halls.base_guild_hall import BaseGuildHall


class CombatHall(BaseGuildHall):
    MAX_MEMBER_COUNT = 3
    AMOUNT_OF_GOLD = 300

    def __init__(self, alias: str):
        super().__init__(alias)

    @property
    def max_member_count(self):
        return self.MAX_MEMBER_COUNT

    def increase_gold(self,min_skill_level_value: int):
        warriors = self._search_member_by_level_skills_role(min_skill_level_value, "Warrior")
        for w in warriors:
            w.gold += self.AMOUNT_OF_GOLD

















