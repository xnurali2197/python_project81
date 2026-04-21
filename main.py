class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, balance):
        self.accounts[account_number] = balance

    def deposit(self, account_number, amount):
        if account_number in self.accounts:
            self.accounts[account_number] += amount
            return True
        return False

    def withdraw(self, account_number, amount):
        if account_number in self.accounts and self.accounts[account_number] >= amount:
            self.accounts[account_number] -= amount
            return True
        return False

    def get_balance(self, account_number):
        if account_number in self.accounts:
            return self.accounts[account_number]
        return None

class CreditSystem:
    def __init__(self):
        self.credit_scores = {}

    def calculate_credit_score(self, account_number, credit_history):
        self.credit_scores[account_number] = sum(credit_history) / len(credit_history)

    def get_credit_score(self, account_number):
        if account_number in self.credit_scores:
            return self.credit_scores[account_number]
        return None

class LoanSystem:
    def __init__(self):
        self.loans = {}

    def apply_for_loan(self, account_number, loan_amount):
        self.loans[account_number] = loan_amount

    def check_loan_status(self, account_number):
        if account_number in self.loans:
            return True
        return False

class Facade:
    def __init__(self):
        self.bank = Bank()
        self.credit_system = CreditSystem()
        self.loan_system = LoanSystem()

    def create_account(self, account_number, balance):
        self.bank.create_account(account_number, balance)

    def deposit(self, account_number, amount):
        self.bank.deposit(account_number, amount)

    def withdraw(self, account_number, amount):
        self.bank.withdraw(account_number, amount)

    def calculate_credit_score(self, account_number, credit_history):
        self.credit_system.calculate_credit_score(account_number, credit_history)

    def apply_for_loan(self, account_number, loan_amount):
        self.loan_system.apply_for_loan(account_number, loan_amount)

    def check_loan_status(self, account_number):
        return self.loan_system.check_loan_status(account_number)

    def get_balance(self, account_number):
        return self.bank.get_balance(account_number)

    def get_credit_score(self, account_number):
        return self.credit_system.get_credit_score(account_number)

facade = Facade()
facade.create_account('12345', 1000)
facade.deposit('12345', 500)
print(facade.get_balance('12345'))
facade.calculate_credit_score('12345', [100, 200, 300])
print(facade.get_credit_score('12345'))
facade.apply_for_loan('12345', 10000)
print(facade.check_loan_status('12345'))