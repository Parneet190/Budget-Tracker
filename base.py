import pandas as pd
import json


SAVE_PATH = "data/save_files/saves.json"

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


def load_csv(path):
    """
    Load csv files in a pre-defined structure. More details in readme.md
    Please go with the format of csv otherwise file would not be loaded.
    """
    data_dict = pd.read_csv(path).to_dict()
    for keys in data_dict["Type"]:
        if data_dict["Type"][keys] == "Income":
            income_expenses["income"]["date"].append(data_dict["Date"][keys])
            income_expenses["income"]["category"].append(data_dict["Category"][keys])
            income_expenses["income"]["amount"].append(data_dict["Amount"][keys])
        elif data_dict["Type"][keys] == "Expense":
            income_expenses["expense"]["date"].append(data_dict["Date"][keys])
            income_expenses["expense"]["category"].append(data_dict["Category"][keys])
            income_expenses["expense"]["amount"].append(data_dict["Amount"][keys])

    return "Read data Successfully"


def load_json(path=SAVE_PATH, load_to=income_expenses):
    """
    Reads json file and load it into income_expenses.
    """
    with open(path) as js:
        data = json.load(js)
    income_expenses["income"]["date"].extend(data["income"]["date"])
    income_expenses["income"]["category"].extend(data["income"]["category"])
    income_expenses["income"]["amount"].extend(data["income"]["amount"])
    income_expenses["expense"]["date"].extend(data["expense"]["date"])
    income_expenses["expense"]["category"].extend(data["expense"]["category"])
    income_expenses["expense"]["amount"].extend(data["expense"]["amount"])
    return "Read data successfully"


def save_json():
    """
    Save new data and overwrites existing one.
    """
    with open(SAVE_PATH, mode="w") as s:
        json.dump(income_expenses, fp=s, indent=4)
    return "Data saved successfully."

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
    income_expenses["income"]["category"].append(category)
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
    income_expenses["expense"]["category"].append(category)
    income_expenses["expense"]["amount"].append(amount)
    return amount



def budget_calculator(ie):
    '''
    Expects income_expenses dictionary
    Cacluates money left by deducting total_expenses from total_income.
    Returns money_left
    '''
    money_left = round(sum(ie["income"]["amount"]) - sum(ie["expense"]["amount"]), 2)
    return money_left



def category_calculator(category, type):
    """
    Calculator a total for particular category.
    Return Total at the end.
    """
    index_list = [i for i, x in enumerate(income_expenses[type]["category"]) if x == category]
    total = 0
    for i in index_list:
        total += income_expenses[type]["amount"][i]
    return total


def show_data():
    print("Income: \n")
    print(pd.DataFrame(income_expenses["income"]))
    print("Expense: \n")
    print(pd.DataFrame(income_expenses["expense"]))

