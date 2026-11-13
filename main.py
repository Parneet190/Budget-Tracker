from base import income_adder, income_expenses, expense_adder
from logo import logo

total_income = 0
total_expenses = 0

# This is the version that calculate 
def budget_calculator():
    '''
    Cacluates money left by deducting total_expenses from total_income.
    Returns money_left
    '''
    money_left = total_income - total_expenses
    return money_left


running = True
print("Welecome")
print(logo)
while running:
    print("This is a terminal version of Expense Tracker :-)")
    choice = input("Do you want to add income or expense? Enter income or expense: ")
    if choice == "income" or choice == "Income":
        total_income += income_adder()
    elif choice == "expense" or choice == "Expense":
        total_expenses += expense_adder()
    else:
        print("Oh something went wrong. Please check if there was a typo: ")
    print(income_expenses)
    print(f"This is the money left out of your budget: {budget_calculator()}")
    running_choice = input("Do you want to continue adding? To continue type yes or else no: ")
    if running_choice == "no" or running_choice == "No":
        running = False
    else:
        print("Welecome Again")