"""Check the Budget Tracker yourself, any time:  python check.py
It works on a scratch database of its own, so budget.sqlite3 is never touched.
Prints PASS or Not yet for each item."""
import os
import tempfile
import pandas as pd
import app as webapp
from budgetdb import DATA, BudgetDB, load_db


def report(ok, item):
    print(("PASS     " if ok else "Not yet  ") + item)
    return ok


scratch = os.path.join(tempfile.mkdtemp(), "scratch.sqlite3")
db = BudgetDB(scratch)
csv = pd.read_csv(os.path.join(DATA, "data_csv.csv"))
for row in csv.itertuples(index=False):
    db.add(str(row.Date).replace(":", "-"), row.Type, row.Category, float(row.Amount))

results = [
    report(db.count() == len(csv), f"every row of data_csv.csv is in SQLite ({db.count()} of {len(csv)})"),
    report(db.totals() == (9742.72, 8257.56, 1485.16),
           "the totals match Milestone 1's hand-added totals (income 9742.72, expenses 8257.56)"),
    report(db.by_category("Expense")[0][0]
           == csv[csv["Type"] == "Expense"].groupby("Category")["Amount"].sum().idxmax(),
           "the largest expense category in SQL is the one pandas finds in the CSV"),
    report(list(load_db(scratch).columns) == ["Date", "Type", "Category", "Amount"],
           "the adapter hands pandas Milestone 1's columns"),
]

webapp.db = db                                   # point the app at the scratch database
client = webapp.app.test_client()                # a pretend browser
for page in ["/", "/transactions", "/transactions?type=Income", "/transactions?type=Expense",
             "/categories", "/categories?type=Income", "/months", "/add"]:
    response = client.get(page)
    results.append(report(response.status_code == 200, f"{page} opens"))

home = client.get("/").get_data(as_text=True)
results.append(report("$1,485.16" in home, "the dashboard shows the budget left from the database"))
results.append(report("Where the money goes" in home and "$4,238.89" in home,
                      "the dashboard charts spending by category (Rent, $4,238.89)"))
results.append(report(db.recent(1)[0][0] == "2026-11-24" and "2026-11-24" in home,
                      "the dashboard lists the newest transactions first"))
webapp.db = BudgetDB(os.path.join(tempfile.mkdtemp(), "empty.sqlite3"))
results.append(report(client.get("/").status_code == 200, "the dashboard opens on an empty database"))
webapp.db = db
results.append(report(db.categories("Expense")[0] == "Clothing" and "Salary" in db.categories("Income"),
                      "every category from the data is listed for its own side, A to Z"))
made = client.post("/categories/new", data={"kind": "Expense", "name": "Tim Horton's"})
results.append(report(made.status_code == 201 and "Tim Horton's" in db.categories("Expense")
                      and "Tim Horton's" not in db.categories("Income"),
                      "the side panel makes a category with a quote in it, for Expense only"))
again = client.post("/categories/new", data={"kind": "Expense", "name": "tim horton's"})
results.append(report(again.status_code == 409 and db.categories("Expense").count("Tim Horton's") == 1,
                      "the same category in other letters is not made twice"))
wrong = client.post("/add", data={"date": "2026-11-28", "kind": "Income",
                                  "category": "Rent", "amount": "4.25"})
results.append(report(wrong.status_code == 400 and db.count() == len(csv),
                      "an expense category is turned back on an income"))
client.post("/add", data={"date": "2026-11-28", "kind": "Expense",
                          "category": "Tim Horton's", "amount": "4.25"})
results.append(report("Tim Horton&#39;s" in client.get("/transactions").get_data(as_text=True),
                      "the form adds a transaction in the new category, and the list shows it"))
bad = client.post("/add", data={"date": "", "kind": "Expense", "category": "", "amount": "abc"})
results.append(report(bad.status_code == 400 and db.count() == len(csv) + 1,
                      "a bad form is turned back with a message, and nothing is added"))

print(f"\n{sum(results)} of {len(results)} passed")
