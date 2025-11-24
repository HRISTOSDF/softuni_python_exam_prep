from project.loans.base_loan import BaseLoan


class MortgageLoan(BaseLoan):
    STUDENT_INTEREST_RATE = 3.5 #parcent
    AMOUNT_OF_LOAN = 50_000.0
    INCREASE_RATE_COEF = 0.5 #percent

    def __init__(self):
        super().__init__(self.STUDENT_INTEREST_RATE, self.AMOUNT_OF_LOAN)


    def increase_interest_rate(self) -> None:
        self.interest_rate += self.INCREASE_RATE_COEF
