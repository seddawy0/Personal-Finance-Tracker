class PersonalFinance:
    def __init__(self, name, monthly_salary, mandatory_expenses):
        self.name = name
        self.monthly_salary = monthly_salary
        self.mandatory_expenses = mandatory_expenses
    def balance_after_expenses(self):
        # balance = self.monthly_salary - self.mandatory_expenses
        return self.monthly_salary - self.mandatory_expenses
    # def balance_percentage(self):
    #     balance_percentage = self.balance_after_expenses() / self.monthly_salary
    #     return balance_percentage
    def savings(self):
        SAVINGS_RATE = 0.6
        # savings_percentage = self.balance_percentage() / 2 + 0.2
        # savings_balance = savings_percentage * self.balance_after_expenses()
        return self.balance_after_expenses() * SAVINGS_RATE
    def luxury(self):
        LUXURY_RATE = 0.4
        # luxury_percentage = self.balance_percentage() / 2
        # luxury_balance = luxury_percentage * self.balance_after_expenses()
        return self.balance_after_expenses() * LUXURY_RATE
