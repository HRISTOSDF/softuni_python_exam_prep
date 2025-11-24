from project.climbers.arctic_climber import ArcticClimber
from project.climbers.base_climber import BaseClimber
from project.climbers.summit_climber import SummitClimber
from project.peaks.arctic_peak import ArcticPeak
from project.peaks.base_peak import BasePeak
from project.peaks.summit_peak import SummitPeak


class SummitQuestManagerApp:
    VALID_CLIMBER_TYPES = {"ArcticClimber":ArcticClimber,
                      "SummitClimber": SummitClimber}
    VALID_PEAK_TYPES = {"ArcticPeak": ArcticPeak,
                        "SummitPeak": SummitPeak}

    def __init__(self):
        self.climbers: list[BaseClimber] = []
        self.peaks: list[BasePeak] = []


    @staticmethod
    def search_if_object_exist(collection, obj_attribute_name, value):
        return next((o for o in collection if getattr(o, obj_attribute_name) == value),None)


    def register_climber(self, climber_type: str, climber_name: str):
        if climber_type not in self.VALID_CLIMBER_TYPES:
            return f"{climber_type} doesn't exist in our register."
        if self.search_if_object_exist(self.climbers, "name", climber_name):
            return f"{climber_name} has been already registered."
        new_climber = self.VALID_CLIMBER_TYPES[climber_type](climber_name)
        self.climbers.append(new_climber)
        return f"{climber_name} is successfully registered as a {climber_type}."


    def peak_wish_list(self, peak_type: str, peak_name: str, peak_elevation: int):
        if peak_type not in self.VALID_PEAK_TYPES:
            return f"{peak_type} is an unknown type of peak."
        new_peak = self.VALID_PEAK_TYPES[peak_type](peak_name, peak_elevation)
        self.peaks.append(new_peak)
        return f"{peak_name} is successfully added to the wish list as a {peak_type}."


    def check_gear(self,climber_name: str, peak_name: str, gear: list[str]):
        desire_peak: BasePeak = self.search_if_object_exist(self.peaks, "name", peak_name)
        current_climber: BaseClimber = self.search_if_object_exist(self.climbers, "name", climber_name)
        check_for_required_gear = [g for g in desire_peak.get_recommended_gear() if g not in gear]
        if not check_for_required_gear:
            return f"{climber_name} is prepared to climb {peak_name}."

        current_climber.is_prepared = False
        return f"{climber_name} is not prepared to climb {peak_name}. Missing gear: {', '.join(sorted(check_for_required_gear))}."

    def perform_climbing(self, climber_name: str, peak_name: str):
        current_climber: BaseClimber = self.search_if_object_exist(self.climbers, "name", climber_name)
        if current_climber is None:
            return f"Climber {climber_name} is not registered yet."
        current_peak: BasePeak = self.search_if_object_exist(self.peaks, "name", peak_name)
        if current_peak is None:
            return f"Peak {peak_name} is not part of the wish list."
        if not current_climber.can_climb():
            current_climber.rest()
            return f"{climber_name} needs more strength to climb {peak_name} and is therefore taking some rest."
        if not current_climber.is_prepared:
            return f"{climber_name} will need to be better prepared next time."
        current_climber.climb(current_peak)
        return f"{climber_name} conquered {peak_name} whose difficulty level is {current_peak.difficulty_level}."

    def get_statistics(self):
        climbers_with_climbed_peaks: list[BaseClimber] = [p for p in self.climbers if p.conquered_peaks]

        climbed_peaks = set()
        for climber in climbers_with_climbed_peaks:
            climbed_peaks.update(climber.conquered_peaks)

        sorted_climbers_by_peaks = sorted(climbers_with_climbed_peaks, key= lambda p: (-len(p.conquered_peaks), p.name))

        result = [f"Total climbed peaks: {len(climbed_peaks)}", "**Climber's statistics:**"]
        for climber in sorted_climbers_by_peaks:
            result.append(str(climber))

        return "\n".join(result)











