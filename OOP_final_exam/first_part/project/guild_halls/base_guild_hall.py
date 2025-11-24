import re
from abc import ABC, abstractmethod

from project.guild_members.base_guild_member import BaseGuildMember


class BaseGuildHall(ABC):
    def __init__(self,alias: str):
        self.alias = alias
        self.members: list[BaseGuildMember] = []



    @property
    def alias(self):
        return self.__alias

    @alias.setter
    def alias(self, value):
        cleaned = value.strip()
        pattern = r"^[A-Za-z\s]{2,}$"
        if not re.fullmatch(pattern, cleaned):
            raise ValueError("Guild hall alias is invalid!")
        self.__alias = cleaned

    @property
    @abstractmethod
    def max_member_count(self):
        pass

    @property
    def reached_max_members(self):
        return self.max_member_count == len(self.members)

    @abstractmethod
    def increase_gold(self, min_skill_level_value: int):
        pass

    def calculate_total_gold(self):
        return sum(member.gold for member in self.members)


    def status(self):
        member_tags = sorted(self._get_tags())
        result = ' *'.join(member_tags) if member_tags else "N/A"
        total_gold = self._get_gold()
        return f"Guild hall: {self.alias}; Members: {result}; Total gold: {total_gold}"



    #Helper Methods

    def _get_tags(self):
        return [member.tag for member in self.members]

    def _get_gold(self):
        return sum(member.gold for member in self.members)

    def _search_member_by_level_skills_role(self,min_skill_level_value, role):
        return [member for member in self.members if member.skill_level >= min_skill_level_value and member.role == role]

    def add_member(self, member: BaseGuildMember):
        self.members.append(member)

    def get_total_skill_level(self):
        return sum(m.skill_level for m in self.members)

    def search_member_by_tag(self, member_tag: str):
        return next((m for m in self.members if m.tag == member_tag),None)
































