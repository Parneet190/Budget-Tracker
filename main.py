from base import income_adder, income_expenses, expense_adder, budget_calculator
from logo import logo




running = True
print(logo)
while running:
    print("-------------------------------------------------------------------------------------------------------------")
    print("This is a terminal version of Budget Tracker :-)")
    print("--------------------------------------------------------------------------------------------------------------")
    choice = input("Do you want to add income or expense? Enter income or expense: ")
    if choice == "income" or choice == "Income":
        total_income += income_adder()
    elif choice == "expense" or choice == "Expense":
        total_expenses += expense_adder()
    else:
        print("Oh something went wrong. Please check if there was a typo: ")
    print(income_expenses)
    print(f"This is the money left out of your budget: {budget_calculator(income_expenses)}")
    running_choice = input("Do you want to continue adding? To continue type yes or else no: ")
    if running_choice == "no" or running_choice == "No":
        running = False
    else:
        print("Welecome Again")