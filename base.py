# Predefined Dictionary structure
income_expenses = {
    "income": {
        "date": [], 
        "category": [],
        "amount": []
        },
    "expense": {
        "date": [], 
        "category": [],
        "amount": []
        }
    }



# This functions add the income and create new category.
def income_adder():
    '''
    Add the income category into the predefined structural dictionary under income key.
    Amounts are stored in list and in decimals.
    Return income amounts.
    '''
    date = input("Please enter the date in this format yyyy:mm:dd : ")
    category = input("Please enter you income Category: ")
    amount = round(float(input("Please enter your income amount: ")),2)
    income_expenses["income"]["date"].append(date)
    income_expenses["income"]["category"].append(category.lower())
    income_expenses["income"]["amount"].append(amount)
    return amount



def expense_adder(): 
    '''
    Add the expense category into the predefined structural dictionary under expense key.
    Can be used to update expense.
    Amounts are stored in list and in decimals.
    Returns Expense amount
    '''
    date = input("Please enter the date in this format yyyy:mm:dd : ")
    category = input("Please enter you expense Category: ")
    amount = round(float(input("Please enter your expense amount: ")), 2)
    income_expenses["expense"]["date"].append(date)
    income_expenses["expense"]["category"].append(category.lower())
    income_expenses["expense"]["amount"].append(amount)
    return amount



def budget_calculator(ie):
    '''
    Expects income_expenses dictionary
    Cacluates money left by deducting total_expenses from total_income.
    Returns money_left
    '''
    money_left = sum(ie["income"]["amount"]) - sum(ie["expense"]["amount"])
    return money_left