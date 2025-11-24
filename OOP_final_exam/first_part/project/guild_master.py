from project.guild_halls.base_guild_hall import BaseGuildHall
from project.guild_halls.combat_hall import CombatHall
from project.guild_halls.magic_tower import MagicTower
from project.guild_members.base_guild_member import BaseGuildMember
from project.guild_members.mage import Mage
from project.guild_members.warrior import Warrior


class GuildMaster:
    VALID_MEMBER_TYPES = {"Warrior":Warrior,
                          "Mage": Mage}
    VALID_GUILD_HALLS = {"CombatHall": CombatHall,
                         "MagicTower":MagicTower}



    def __init__(self):
        self.members: list[BaseGuildMember] = []
        self.guild_halls: list[BaseGuildHall] = []


    def add_member(self,member_type: str, member_tag: str, member_gold: int):
        if member_type not in self.VALID_MEMBER_TYPES:
            raise ValueError("Invalid member type!")
        if self._search_member_by_tag(member_tag) is not None:
            raise ValueError(f"{member_tag} has already been added!")
        new_member = self.VALID_MEMBER_TYPES[member_type](member_tag, member_gold)
        self.members.append(new_member)
        return f"{member_tag} is successfully added as {member_type}."


    def add_guild_hall(self,guild_hall_type: str, guild_hall_alias: str):
        if guild_hall_type not in self.VALID_GUILD_HALLS:
            raise ValueError("Invalid guild hall type!")
        if self._search_guild_hall_by_alias(guild_hall_alias) is not None:
            raise ValueError(f"{guild_hall_alias} has already been added!")
        new_guild_hall = self.VALID_GUILD_HALLS[guild_hall_type](guild_hall_alias)
        self.guild_halls.append(new_guild_hall)
        return f"{guild_hall_alias} is successfully added as a {guild_hall_type}."


    def assign_member(self,guild_hall_alias: str, member_type: str):
        guild_hall = self._search_guild_hall_by_alias(guild_hall_alias)
        if guild_hall is None:
            raise ValueError(f"Guild hall {guild_hall_alias} does not exist!")
        member = self._search_member_by_type(member_type)
        if member is None:
            raise ValueError("No available members of the type!")

        if guild_hall.reached_max_members:
            return "Maximum member count reached. Assignment is impossible."
        self.members.remove(member)
        guild_hall.add_member(member)
        return f"{member.tag} was assigned to {guild_hall_alias}."


    @staticmethod
    def practice_members(guild_hall: BaseGuildHall, sessions_number: int):
        for _ in range(sessions_number):
            for member in guild_hall.members:
                member.practice()
        return f"{guild_hall.alias} members have {guild_hall.get_total_skill_level()} total skill level after {sessions_number} practice session/s."


    def unassign_member(self,guild_hall: BaseGuildHall, member_tag: str):
        member = guild_hall.search_member_by_tag(member_tag)
        if member is None or member.reached_max_skill_level:
            return "The unassignment process was canceled."
        guild_hall.members.remove(member)
        self.members.append(member)
        return f"Unassigned member {member_tag}."


    def guild_update(self,min_skill_level_value: int):
        for hall in self.guild_halls:
            hall.increase_gold(min_skill_level_value)

        result = ["<<<Guild Updated Status>>>", f"Unassigned members count: {len(self.members)}", f"Guild halls count: {len(self.guild_halls)}"]
        sorted_guild_halls = sorted(self.guild_halls, key= lambda member: (-len(member.members), member.alias))
        for hall in sorted_guild_halls:
            result.append(">>>" + hall.status())
        return "\n".join(result)








    #Helper methods

    def _search_member_by_tag(self, member_tag):
        return next((member for member in self.members if member.tag == member_tag),None)

    def _search_member_by_type(self,member_type):
        return next((m for m in self.members if m.__class__.__name__ == member_type),None)


    def _search_guild_hall_by_alias(self, alias):
        return next((a for a in self.guild_halls if a.alias == alias),None)

































































































