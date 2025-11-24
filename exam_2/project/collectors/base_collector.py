import re
from abc import ABC, abstractmethod

from project.artifacts.base_artifact import BaseArtifact


class BaseCollector(ABC):
    MIN_REQUIRED_MONEY = 0.0
    MIN_REQUIRED_SPACE = 0



    def __init__(self, name: str, available_money: float, available_space: int):
        self.name = name
        self.available_money = available_money
        self.available_space = available_space
        self.purchased_artifacts: list[BaseArtifact] = []


    @property
    def artifacts_count(self):
        return len(self.purchased_artifacts)

    @property
    def sorted_purchased_artifacts(self):
        return sorted(self.purchased_artifacts, key= lambda a: a.name, reverse= True)

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        pattern = r"^[a-zA-Z0-9]+(?:\s[a-zA-Z0-9]+)*$"
        if not re.fullmatch(pattern, value):
            raise ValueError("Collector name must contain letters, numbers, and optional white spaces between them!")
        self.__name = value

    @property
    def available_money(self):
        return self.__available_money

    @available_money.setter
    def available_money(self, value):
        if value < self.MIN_REQUIRED_MONEY:
            raise ValueError("A collector cannot have a negative amount of money!")
        self.__available_money = value




    @property
    def available_space(self):
        return self.__available_space

    @available_space.setter
    def available_space(self, value):
        if value < self.MIN_REQUIRED_SPACE:
            raise ValueError("A collector cannot have a negative space available for exhibitions!")
        self.__available_space = value


    @abstractmethod
    def increase_money(self):
        pass


    def can_purchase(self, artifact_price: float, artifact_space_required: int):
        return self.available_money >= artifact_price and self.available_space >= artifact_space_required


    def __str__(self):
        artefacts = self.sorted_purchased_artifacts
        artefact_names = ", ".join(a.name for a in artefacts) if artefacts else "none"
        return (f"Collector name: {self.name}; Money available: {self.available_money:.2f}; Space available: {self.available_space};"
                f" Artifacts: {artefact_names}")



    #Helper methods



    def reduce_money(self,artefact: BaseArtifact):
        self.available_money -= artefact.price

    def reduce_space(self, artefact: BaseArtifact):
        self.available_space -= artefact.space_required

    def add_purchased_artifacts(self,artefact: BaseArtifact):
        self.purchased_artifacts.append(artefact)


    def remove_purchased_artifacts(self, artefact: BaseArtifact):
        self.purchased_artifacts.remove(artefact)
















