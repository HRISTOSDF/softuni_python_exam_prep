from project.artifacts.base_artifact import BaseArtifact
from project.artifacts.contemporary_artifact import ContemporaryArtifact
from project.artifacts.renaissance_artifact import RenaissanceArtifact
from project.collectors.base_collector import BaseCollector
from project.collectors.museum import Museum
from project.collectors.private_collector import PrivateCollector


class AuctionHouseManagerApp:
    VALID_ARTIFACTS = {"RenaissanceArtifact": RenaissanceArtifact,
                       "ContemporaryArtifact": ContemporaryArtifact}

    VALID_COLLECTOR_TYPES = {"Museum": Museum,
                             "PrivateCollector": PrivateCollector}

    def __init__(self):
        self.artifacts: list[BaseArtifact] = []
        self.collectors: list[BaseCollector] = []

    def register_artifact(self, artifact_type: str, artifact_name: str, artifact_price: float, artifact_space: int):
        if artifact_type not in self.VALID_ARTIFACTS:
            raise ValueError("Unknown artifact type!")
        if self._find_artifact_by_name(artifact_name) is not None:
            raise ValueError(f"{artifact_name} has been already registered!")
        new_artifact = self.VALID_ARTIFACTS[artifact_type](artifact_name, artifact_price, artifact_space)
        self.artifacts.append(new_artifact)
        return f"{artifact_name} is successfully added to the auction as {artifact_type}."

    def register_collector(self,collector_type: str, collector_name: str):
        if collector_type not in self.VALID_COLLECTOR_TYPES:
            raise ValueError("Unknown collector type!")
        if self._find_collector_by_name(collector_name) is not None:
            raise ValueError(f"{collector_name} has been already registered!")
        new_collector = self.VALID_COLLECTOR_TYPES[collector_type](collector_name)
        self.collectors.append(new_collector)
        return f"{collector_name} is successfully registered as a {collector_type}."


    def perform_purchase(self, collector_name: str, artifact_name: str):
        collector = self._find_collector_by_name(collector_name)
        if collector is None:
            raise ValueError(f"Collector {collector_name} is not registered to the auction!")
        artifact = self._find_artifact_by_name(artifact_name)
        if artifact is None:
            raise ValueError(f"Artifact {artifact_name} is not registered to the auction!")
        if not collector.can_purchase(artifact.price, artifact.space_required):
            return "Purchase is impossible."
        self.artifacts.remove(artifact)
        collector.add_purchased_artifacts(artifact)
        collector.reduce_money(artifact)
        collector.reduce_space(artifact)
        return f"{collector_name} purchased {artifact_name} for a price of {artifact.price:.2f}."


    def remove_artifact(self, artifact_name: str):
        artifact = self._find_artifact_by_name(artifact_name)
        if artifact is None:
            return "No such artifact."
        self.artifacts.remove(artifact)
        return f"Removed {artifact.artifact_information()}"

    def fundraising_campaigns(self,max_money: float):
        fundraised_collectors_count = 0
        for collector in self.collectors:
            if collector.available_money <= max_money:
                collector.increase_money()
                fundraised_collectors_count += 1
        return f"{fundraised_collectors_count} collector/s increased their available money."


    def get_auction_report(self):
        collectors = self.sorted_collectors()
        result = ["**Auction statistics**", f"Total number of sold artifacts: {self.total_sold_artifacts}",
                  f"Available artifacts for sale: {len(self.artifacts)}","*" * 3]

        for c in collectors:
            result.append(str(c))

        return "\n".join(result)








    #Helper methods
    @property
    def total_sold_artifacts(self):
        return sum(a.artifacts_count for a in self.collectors)

    def sorted_collectors(self):
        return sorted(self.collectors, key= lambda c: (-len(c.purchased_artifacts), c.name))

    def _find_artifact_by_name(self, name):
        return next((artifact for artifact in self.artifacts if artifact.name == name),None)

    def _find_collector_by_name(self, name):
        return next((c for c in self.collectors if c.name == name), None)











