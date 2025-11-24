from project.loans.base_loan import BaseLoan


class StudentLoan(BaseLoan):
    STUDENT_INTEREST_RATE = 1.5 #parcent
    AMOUNT_OF_LOAN = 2000.0
    INCREASE_RATE_COEF = 0.2 #percent

    def __init__(self):
        super().__init__(self.STUDENT_INTEREST_RATE, self.AMOUNT_OF_LOAN)


    def increase_interest_rate(self) -> None:
        self.interest_rate += self.INCREASE_RATE_COEF

