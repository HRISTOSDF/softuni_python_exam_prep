from project.divers.base_diver import BaseDiver
from project.divers.free_diver import FreeDiver
from project.divers.scuba_diver import ScubaDiver
from project.fish.base_fish import BaseFish
from project.fish.deep_sea_fish import DeepSeaFish
from project.fish.predatory_fish import PredatoryFish


class NauticalCatchChallengeApp:
    VALID_DIVER_TYPES = {"FreeDiver": FreeDiver,
                         "ScubaDiver": ScubaDiver}
    VALID_FISH_TYPES = {"PredatoryFish":PredatoryFish,
                        "DeepSeaFish": DeepSeaFish}



    def __init__(self):
        self.divers: list[BaseDiver] = []
        self.fish_list: list[BaseFish] = []

    @staticmethod
    def search_for_object_in_collection(collection, obj_attribute_name, value):
        return next((o for o in collection if getattr(o, obj_attribute_name) == value),None)

    def dive_into_competition(self,diver_type: str, diver_name: str):
        if diver_type not in self.VALID_DIVER_TYPES:
            return f"{diver_type} is not allowed in our competition."
        if self.search_for_object_in_collection(self.divers,"name", diver_name):
            return f"{diver_name} is already a participant."
        new_diver = self.VALID_DIVER_TYPES[diver_type](diver_name)
        self.divers.append(new_diver)
        return f"{diver_name} is successfully registered for the competition as a {diver_type}."

    def swim_into_competition(self, fish_type: str, fish_name: str, points: float):
        if fish_type not in self. VALID_FISH_TYPES:
            return f"{fish_type} is forbidden for chasing in our competition."
        if self.search_for_object_in_collection(self.fish_list, "name", fish_name):
            return f"{fish_name} is already permitted."
        new_fish = self.VALID_FISH_TYPES[fish_type](fish_name, points)
        self.fish_list.append(new_fish)
        return f"{fish_name} is allowed for chasing as a {fish_type}."


    def chase_fish(self,diver_name: str, fish_name: str, is_lucky: bool):
        current_diver: BaseDiver = self.search_for_object_in_collection(self.divers,"name", diver_name)
        if current_diver is None:
            return f"{diver_name} is not registered for the competition."
        current_fish: BaseFish = self.search_for_object_in_collection(self.fish_list, "name", fish_name)
        if current_fish is None:
            return f"The {fish_name} is not allowed to be caught in this competition."
        if current_diver.has_health_issue:
            return f"{diver_name} will not be allowed to dive, due to health issues."

        if current_diver.oxygen_level < current_fish.time_to_catch:
            current_diver.miss(current_fish.time_to_catch)
            return f"{diver_name} missed a good {fish_name}."
        if current_diver.oxygen_level == current_fish.time_to_catch:
            if is_lucky:
                current_diver.hit(current_fish)
                return f"{diver_name} hits a {current_fish.points}pt. {fish_name}."
            else:
                current_diver.miss(current_fish.time_to_catch)
                return f"{diver_name} missed a good {fish_name}."
        current_diver.hit(current_fish)
        return f"{diver_name} hits a {current_fish.points}pt. {fish_name}."

    def health_recovery(self):
        recovered_divers_count = 0
        for diver in self.divers:
            if diver.has_health_issue:
                diver.has_health_issue = False
                diver.renew_oxy()
                recovered_divers_count += 1
        return f"Divers recovered: {recovered_divers_count}"

    def diver_catch_report(self,diver_name: str):
        current_diver: BaseDiver = self.search_for_object_in_collection(self.divers, "name", diver_name)

        result = [f"**{diver_name} Catch Report**"]
        for fish in current_diver.catch:
            result.append(fish.fish_details())
        return "\n".join(result)


    def competition_statistics(self):
        divers_with_good_health_issue = [diver for diver in self.divers if not diver.has_health_issue]
        sorted_divers = sorted(divers_with_good_health_issue, key= lambda diver: (-diver.competition_points, -len(diver.catch), diver.name))
        result = ["**Nautical Catch Challenge Statistics**"]

        for diver in sorted_divers:
            result.append(str(diver))

        return "\n".join(result)


























