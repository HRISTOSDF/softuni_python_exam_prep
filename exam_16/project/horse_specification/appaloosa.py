from project.horse_specification.horse import Horse


class Appaloosa(Horse):
    MAX_SPEED = 120
    SPEED_IMPROVEMENT_STEP = 2

    @property
    def max_speed(self):
        return self.MAX_SPEED

    def train(self):
        # if self.speed + self.SPEED_IMPROVEMENT_STEP > self.MAX_SPEED:
        #     self.speed = self.MAX_SPEED
        # else:
        #     self.speed += self.SPEED_IMPROVEMENT_STEP
        self.speed = min(self.MAX_SPEED, self.speed + self.SPEED_IMPROVEMENT_STEP)
