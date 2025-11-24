from project.peaks.base_peak import BasePeak


class ArcticPeak(BasePeak):
    RECOMMENDED_GEAR = ["Ice axe", "Crampons", "Insulated clothing", "Helmet"]
    MIN_REQUIREMENT_EXTREME_ELEVATION = 3000
    MIN_REQUIREMENT_ADVANCED_ELEVATION =  2000


    def get_recommended_gear(self):
        return self.RECOMMENDED_GEAR

    def calculate_difficulty_level(self):
        if self.elevation > self.MIN_REQUIREMENT_EXTREME_ELEVATION:
            return "Extreme"
        if self.elevation >= self.MIN_REQUIREMENT_ADVANCED_ELEVATION:
            return "Advanced"
