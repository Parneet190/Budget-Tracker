# Budget Tracker

Budget Tracker, local only for now: I am finishing the pages before I deploy it on PythonAnywhere for the final package.

To run it on your own computer, in this folder (Terminal, or the Anaconda Prompt on Windows):

1. `pip install -r requirements.txt`   (once: Flask and pandas)
2. `python migrate.py`   (once: builds budget.sqlite3 from data/data_csv.csv, my Milestone 1 data)
3. `flask run`, then open http://127.0.0.1:5000   (if `flask` is not found, use `python -m flask run`)
4. The pages to click, from the menu at the top:
   - **Dashboard** (the home page): the budget left, income in and out for each month as bars, where the money goes and where it comes from by category, and the five newest transactions
   - **Transactions**: every transaction, newest first; click Income or Expenses to see one side
   - **Categories**: each category's total and its share; switch between Expenses and Income
   - **Months**: income, expenses and money left for each month
   - **Add a transaction**: pick Income or Expense, and the Category dropdown lists that type's categories. To make a new one, choose "Create a new category…" at the bottom of the dropdown: a side panel opens, you name it, and it is added and chosen for you. Fill in the rest and click Add transaction; you land on the list, with your new row at the top, and the Dashboard changes with it

CTRL+C stops the server. `python check.py` (optional) tests the model and every page on a scratch database and prints PASS or Not yet for each item.

## Where each piece lives (MVC)

| Piece | File | What it does |
| --- | --- | --- |
| Controller | `app.py` | each route reads the request, asks the model, picks a template |
| Model | `budgetdb.py` | `BudgetDB` owns every SQL statement; `load_db` hands rows to pandas |
| Views | `templates/`, `static/` | each page shows what the model hands back, with no SQL in it; `add.js` swaps the dropdown and runs the side panel |
| Data | `budget.sqlite3` | built by `migrate.py` from `data/data_csv.csv`; opened with a path built from `BASE` |

Two patterns, each named in a comment where it lives, in `budgetdb.py`:

- **Facade** (Meeting 10): `BudgetDB` is the app's one door to the database.
- **Adapter** (Meeting 10): `load_db` turns database rows into the table Milestone 1's pandas code expects (Date, Type, Category, Amount), so the monthly comparison runs on the database.

## Milestone 1 (still here)

- `milestone-1.ipynb`: the analysis notebook. Open it from this folder, then Kernel, Restart & Run All (needs `pip install notebook`).
- `base.py` (load, save, calculate), `main.py` (terminal menu, `python main.py`), `logo.py` (banner).

## AI Used

I used AI for creating Javascript file for the dropdown of the add expense or add income input. This was done as I don't know how to code in Javascript for front-end. And I was not able to implement using this Python or CSS or HTML alone.