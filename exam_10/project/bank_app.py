from project.clients.adult import Adult
from project.clients.base_client import BaseClient
from project.clients.student import Student
from project.loans.base_loan import BaseLoan
from project.loans.mortgage_loan import MortgageLoan
from project.loans.student_loan import StudentLoan


class BankApp:
    VALID_TYPE_OF_LOANS = {"StudentLoan": StudentLoan,
                           "MortgageLoan": MortgageLoan}

    VALID_TYPE_OF_CLIENTS = {"Student":Student,
                             "Adult": Adult}

    MATCH_NAME_ADAPTOR_MAPPER = {"StudentLoan": "Student",
                                 "MortgageLoan": "Adult"}


    def __init__(self, capacity: int):
        self.capacity = capacity
        self.loans: list[BaseLoan] = []
        self.clients: list[BaseClient] = []

    @staticmethod
    def search_for_object(collection, attribute_name, value) -> BaseClient | BaseLoan | None:
        return next((o for o in collection if getattr(o, attribute_name)== value), None)

    def add_loan(self,loan_type: str)->str:
        if loan_type not in self.VALID_TYPE_OF_LOANS:
            raise Exception("Invalid loan type!")
        new_loan = self.VALID_TYPE_OF_LOANS[loan_type]()
        self.loans.append(new_loan)
        return f"{loan_type} was successfully added."


    def add_client(self,client_type: str, client_name: str, client_id: str, income: float)->str:
        if client_type not in self.VALID_TYPE_OF_CLIENTS:
            raise Exception("Invalid client type!")
        if len(self.clients) == self.capacity:
            return "Not enough bank capacity."
        new_client = self.VALID_TYPE_OF_CLIENTS[client_type](client_name, client_id, income)
        self.clients.append(new_client)
        return f"{client_type} was successfully added."

    def grant_loan(self, loan_type: str, client_id: str)->str:
        loan_class = self.VALID_TYPE_OF_LOANS.get(loan_type)
        client: BaseClient = self.search_for_object(self.clients,"client_id", client_id)
        loan = next((l for l in self.loans if isinstance(l, loan_class)), None)
        if type(client).__name__ != self.MATCH_NAME_ADAPTOR_MAPPER[type(loan).__name__]:
            raise Exception("Inappropriate loan type!")
        self.loans.remove(loan)
        client.loans.append(loan)
        return f"Successfully granted {loan_type} to {client.name} with ID {client_id}."

    def remove_client(self,client_id: str) -> str:
        client_to_remove: BaseClient = self.search_for_object(self.clients,"client_id", client_id)
        if client_to_remove is None:
            raise Exception("No such client!")
        if client_to_remove.loans:
            raise Exception("The client has loans! Removal is impossible!")
        self.clients.remove(client_to_remove)
        return f"Successfully removed {client_to_remove.name} with ID {client_id}."

    def increase_loan_interest(self,loan_type: str)->str:
        count_of_loans = 0
        for loan in self.loans:
            if isinstance(loan, self.VALID_TYPE_OF_LOANS[loan_type]):
                loan.increase_interest_rate()
                count_of_loans += 1
        return f"Successfully changed {count_of_loans} loans."


    def increase_clients_interest(self,min_rate: float)->str:
        clients_to_increase_rate = 0
        for client in self.clients:
            if client.interest < min_rate:
                client.increase_clients_interest()
                clients_to_increase_rate += 1
        return f"Number of clients affected: {clients_to_increase_rate}."


    def get_statistics(self)->str:
        result = [f"Active Clients: {len(self.clients)}", ]
        total_client_income = sum(client.income for client in self.clients)
        result.append(f"Total Income: {total_client_income:.2f}")
        loans_count_granted_to_clients = sum(len(client.loans) for client in self.clients)
        total_granted_sum = sum(sum(l.amount for l in client.loans) for client in self.clients)
        result.append(f"Granted Loans: {loans_count_granted_to_clients}, Total Sum: {total_granted_sum:.2f}")
        loans_sum_not_granted = sum(loan.amount for loan in self.loans)
        result.append(f"Available Loans: {len(self.loans)}, Total Sum: {loans_sum_not_granted:.2f}")
        sum_of_clients_interest = sum(client.interest for client in self.clients)
        try:
            avg_client_interest_rate = sum_of_clients_interest / len(self.clients)
        except ZeroDivisionError:
            avg_client_interest_rate = 0
        result.append(f"Average Client Interest Rate: {avg_client_interest_rate:.2f}")

        return "\n".join(result)



















