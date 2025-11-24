from project.horse_specification.horse import Horse


class Thoroughbred(Horse):
    MAX_SPEED = 140
    SPEED_IMPROVEMENT_STEP = 3

    @property
    def max_speed(self):
        return self.MAX_SPEED

    def train(self):
        # if self.speed + self.SPEED_IMPROVEMENT_STEP > self.MAX_SPEED:
        #     self.speed = self.MAX_SPEED
        # else:
        #     self.speed += self.SPEED_IMPROVEMENT_STEP

        self.speed = min(self.MAX_SPEED, self.speed + self.SPEED_IMPROVEMENT_STEP)
