############################### Personal Finance Tracker ###############################
class PersonalFinance:
    def __init__(self, name, monthly_salary, mandatory_expenses):
        self.name = name
        self.monthly_salary = monthly_salary
        self.mandatory_expenses = mandatory_expenses
    def balance_after_expenses(self):
        return self.monthly_salary - self.mandatory_expenses
    def savings(self):
        SAVINGS_RATE = 0.6
        return self.balance_after_expenses() * SAVINGS_RATE
    def luxury(self):
        LUXURY_RATE = 0.4
        return self.balance_after_expenses() * LUXURY_RATE

def validation():
    # Name Validation
    while True:
        try:
            name = input("Enter your name: ")
            if name == "":
                print("Name can't be empty")
                continue
            break
        except Exception:
            print("Something went wrong! Please try again")
    # Salary Validation
    while True:
        try:
            monthly_salary = float(input("Enter your monthly salary: "))
            if monthly_salary <= 0:
                print("Salary can't be less than or equal zero!")
                continue
            break
        except ValueError:
            print("You can only enter numbers!")
        except Exception:
            print("Something went wrong! Please try again")
    # Expenses Validation
    while True:
        try:
            mandatory_expenses = float(input("Enter your mandatory expenses: "))
            if mandatory_expenses < 0:
                print("Expenses can't be less than zero!")
                continue
            break
        except ValueError:
            print("You can only enter numbers!")
        except Exception:
            print("Something went wrong! Please try again")
    return name, monthly_salary, mandatory_expenses