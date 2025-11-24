from project.peaks.base_peak import BasePeak


class SummitPeak(BasePeak):
    RECOMMENDED_GEAR = ["Climbing helmet", "Harness", "Climbing shoes", "Ropes"]
    MIN_REQUIREMENT_EXTREME_ELEVATION = 2500
    MIN_REQUIREMENT_ADVANCED_ELEVATION =  1500


    def get_recommended_gear(self):
        return self.RECOMMENDED_GEAR

    def calculate_difficulty_level(self):
        if self.elevation > self.MIN_REQUIREMENT_EXTREME_ELEVATION:
            return "Extreme"
        if self.elevation >= self.MIN_REQUIREMENT_ADVANCED_ELEVATION:
            return "Advanced"
