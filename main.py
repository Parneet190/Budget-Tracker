from base import income_adder, income_expenses, expense_adder, budget_calculator, show_data, load_csv, category_calculator
from logo import logo




running = True
print(logo)
while running:
    print("-------------------------------------------------------------------------------------------------------------")
    print("This is a terminal version of Budget Tracker :-)")
    print("--------------------------------------------------------------------------------------------------------------")
    choice = input("""
                    Please select from the following: 
                    (1) Add Income
                    (2) Add Expenses
                    (3) Calculate Budget
                    (4) Total of a category
                    (5) Show data entered
                    (6) Load CSV file
                    Please enter a number or type the option: 
                    """).lower()                         #added lower at the end in case if user typed something in capital.
    if choice == "1" or choice == "add income":
        income_adder()
    elif choice == "2" or choice == "add expense":
        expense_adder()
    elif choice == "3" or choice == "calculate budget":
        print(f"This is the budget: {budget_calculator(income_expenses)}")
    elif choice == "4" or choice =="total of a category":
        type = input("Do you want a total of income or expense: ").lower()
        print("------------------------------------------------------------------------------")
        for i, c in enumerate(set(income_expenses[type]["category"])):               #Prints every category so user knows which he entered
            print(f"({i}) {c}")
        category = input("Please select category from above and type it exactly: ")
        if category in income_expenses[type]["category"]:
            print(category_calculator(category, type))
        else:
            print("There must be a type. Please try again next time.")
    elif choice == "5" or choice == "show data entered":
        print("Below is the data: ")
        show_data()
    elif choice == "6" or choice == "load csv file":
        file_path = input("Paste the Absolute Path here: ")
        load_csv(path=file_path)
    else:
        print("Oh something went wrong. Please check if there was a typo: ")
    running_choice = input("Do you want to continue adding? To continue type yes or else no: ")
    if running_choice == "no" or running_choice == "No":
        running = False
    else:
        print("Welecome Again")