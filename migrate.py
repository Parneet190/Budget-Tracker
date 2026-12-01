"""Move Milestone 1's data, data/data_csv.csv, into the database, one transaction
at a time, through the facade:  python migrate.py   (run it once, before flask run).
Running it again does nothing, so no row goes in twice. To start over, delete
budget.sqlite3 and run it again."""
import os
import pandas as pd
from budgetdb import DATA, DB, BudgetDB

db = BudgetDB()
if db.count():
    print(f"{os.path.basename(DB)} already holds {db.count()} transactions; nothing added.")
    print("To rebuild it from the CSV, delete budget.sqlite3 and run python migrate.py again.")
else:
    csv = pd.read_csv(os.path.join(DATA, "data_csv.csv"))
    for row in csv.itertuples(index=False):
        db.add(date=str(row.Date).strip().replace(":", "-"),    # 2026:09:02 -> 2026-09-02
               kind=str(row.Type).strip().title(),
               category=str(row.Category).strip(),
               amount=float(row.Amount))
    print(f"{db.count()} transactions in {os.path.basename(DB)}")
