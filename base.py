# Predefined Dictionary structure
income_expenses = {
    "income": {},
    "expense": {}
}



# This functions add the income and create new category.
def income_adder():
    '''
    Add the income category into the predefined structural dictionary under income key.
    Can be used to update income.
    Amounts are stored in list and in decimals.
    Return income amounts.
    '''
    date = input("Please enter the date in this format yyyy:mm:dd : ")
    income_category = input("Please enter you income Category. You can use job, bank interest, any other income: ")
    if income_category not in income_expenses["income"].keys():
        income_expenses["income"][income_category] = {}
    income_amount = float(input("Please enter your income amount: "))
    if date not in income_expenses["income"][income_category].keys():
        income_expenses["income"][income_category][date] = []
    income_expenses["income"][income_category][date].append(income_amount)
    return income_amount



def expense_adder(): 
    '''
    Add the expense category into the predefined structural dictionary under expense key.
    Can be used to update expense.
    Amounts are stored in list and in decimals.
    Returns Expense amount
    '''
    date = input("Please enter the date in this format yyyy:mm:dd : ")
    expense_category = input("Please enter you expense Category: ")
    expense_amount = float(input("Please enter your expense amount: "))
    if expense_category not in income_expenses["income"].keys():
        income_expenses["expense"][expense_category] = {}
    if date not in income_expenses["income"][expense_category].keys():
        income_expenses["expense"][expense_category][date] = []
    income_expenses["expense"][expense_category][date].append(expense_amount)
    return expense_amount


