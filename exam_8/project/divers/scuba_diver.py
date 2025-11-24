from project.divers.base_diver import BaseDiver


class ScubaDiver(BaseDiver):
    INITIAL_OXYGEN = 540

    def __init__(self, name: str):
        super().__init__(name, self.INITIAL_OXYGEN)

    def miss(self, time_to_catch: int):
        oxygen_reduction = round(time_to_catch * 0.3)
        self.oxygen_level = max(0, self.oxygen_level - oxygen_reduction)
        if self.oxygen_level == 0: #това го добявих заради условието на мениджър класа
            self.update_health_status()

    def renew_oxy(self):
        self.oxygen_level = self.INITIAL_OXYGEN
