from project.climbers.base_climber import BaseClimber
from project.peaks.base_peak import BasePeak


class ArcticClimber(BaseClimber):
    INITIAL_STRENGTH = 200
    MIN_STRENGTH_REQUIREMENT_TO_CLIMB = 100
    LEVEL_OF_STRENGTH_REDUCING = {"Extreme": 20 * 2,
                                  "Advanced": 20 * 1.5}


    def __init__(self, name: str):
        super().__init__(name, self.INITIAL_STRENGTH)


    def can_climb(self):
        return self.strength >= self.MIN_STRENGTH_REQUIREMENT_TO_CLIMB

    def climb(self, peak : BasePeak):
        self.strength -= self.LEVEL_OF_STRENGTH_REDUCING[peak.difficulty_level]
        self.conquered_peaks.append(peak.name)
