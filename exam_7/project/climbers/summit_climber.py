from project.climbers.base_climber import BaseClimber
from project.peaks.base_peak import BasePeak


class SummitClimber(BaseClimber):
    INITIAL_STRENGTH = 150
    MIN_STRENGTH_REQUIREMENT_TO_CLIMB = 75
    LEVEL_OF_STRENGTH_REDUCING = {"Extreme": 30 * 2.5,
                                  "Advanced": 30 * 1.3}


    def __init__(self, name: str):
        super().__init__(name, self.INITIAL_STRENGTH)


    def can_climb(self):
        return self.strength >= self.MIN_STRENGTH_REQUIREMENT_TO_CLIMB

    def climb(self, peak : BasePeak):
        self.strength -= self.LEVEL_OF_STRENGTH_REDUCING[peak.difficulty_level]
        self.conquered_peaks.append(peak.name)
