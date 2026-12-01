"""Budget Tracker, the web app (Milestone 2). This file is the controller.

The map (Meeting 11, MVC):
  Model       budgetdb.py   BudgetDB owns every SQL statement; load_db adapts rows for pandas
  Views       templates/    each page shows what the model hands back, no SQL in them
  Controller  app.py        each route reads the request, asks the model, picks a template
"""
from datetime import date
from flask import Flask, render_template, request, redirect, jsonify
from budgetdb import BudgetDB, KINDS

app = Flask(__name__)
db = BudgetDB()          # the facade: the only part of the database this app knows


@app.template_filter("money")
def money(value):
    """1485.16 -> $1,485.16 and -20.5 -> -$20.50, on every page."""
    return f"-${-value:,.2f}" if value < 0 else f"${value:,.2f}"


def bars(rows, top=5):
    """(label, amount) rows, largest first, become (label, amount, share %, bar width %)
    for a bar chart. Past the top five, the rest are summed into one row."""
    if len(rows) > top + 1:
        rest = rows[top:]
        rows = rows[:top] + [(f"{len(rest)} other categories", round(sum(a for _, a in rest), 2))]
    total = sum(amount for _, amount in rows)
    widest = max((amount for _, amount in rows), default=0)
    return [(label, amount, amount / total * 100, amount / widest * 100) for label, amount in rows]


@app.get("/")
def dashboard():
    income, expense, left = db.totals()
    months = db.monthly()
    last_two = months[-2:]                           # the two most recent months
    change = round(last_two[1][2] - last_two[0][2], 2) if len(last_two) == 2 else None
    shown = months[-6:]                              # the chart shows up to six months
    widest = max([max(i, e) for _, i, e, _ in shown], default=0) or 1
    month_bars = [(month, i, e, kept, i / widest * 100, e / widest * 100)
                  for month, i, e, kept in shown]
    return render_template("index.html", income=income, expense=expense, left=left,
                           kept=left / income * 100 if income else None,
                           count=db.count(), first=months[0][0] if months else None,
                           last=months[-1][0] if months else None,
                           month_bars=month_bars, last_two=last_two, change=change,
                           spending=bars(db.by_category("Expense")),
                           earning=bars(db.by_category("Income")),
                           recent=db.recent(5))


@app.get("/transactions")
def transactions():
    kind = request.args.get("type")
    if kind not in KINDS:
        kind = None                                  # anything else shows both sides
    return render_template("transactions.html", rows=db.transactions(kind), kind=kind)


@app.get("/categories")
def categories():
    kind = request.args.get("type", "Expense")
    if kind not in KINDS:
        kind = "Expense"
    rows = db.by_category(kind)
    total = sum(amount for _, amount in rows)
    shares = [(category, amount, amount / total * 100) for category, amount in rows]
    return render_template("categories.html", rows=shares, kind=kind, total=total)


@app.get("/months")
def months():
    return render_template("months.html", rows=db.monthly())


def category_lists():
    """Both sides' categories, for the form's dropdown: {"Income": [...], "Expense": [...]}."""
    return {kind: db.categories(kind) for kind in KINDS}


@app.get("/add")
def add_form():
    return render_template("add.html", errors=[], categories=category_lists(),
                           form={"date": date.today().isoformat(), "kind": "Expense"})


@app.post("/add")
def add():
    form = {key: request.form.get(key, "").strip() for key in ("date", "kind", "category", "amount")}
    errors = []
    try:
        date.fromisoformat(form["date"])
    except ValueError:
        errors.append("Enter the date as yyyy-mm-dd.")
    if form["kind"] not in KINDS:
        errors.append("Choose Income or Expense.")
    elif not form["category"]:
        errors.append("Choose a category, or create a new one.")
    elif not db.find_category(form["kind"], form["category"]):
        errors.append(f"{form['category']} is not an {form['kind'].lower()} category yet. "
                      "Choose one from the list, or create it.")
    try:
        amount = float(form["amount"])
        if amount <= 0:
            errors.append("Enter an amount above zero.")
    except ValueError:
        errors.append("Enter the amount as a number, such as 64.96.")

    if errors:
        return render_template("add.html", errors=errors, form=form,
                               categories=category_lists()), 400
    db.add(form["date"], form["kind"], db.find_category(form["kind"], form["category"]), amount)
    return redirect(f"/transactions?type={form['kind']}")


@app.post("/categories/new")
def new_category():
    """The side panel's form: make one category for Income or Expense. Answers in JSON,
    so the page can add it to the dropdown without reloading (and losing what was typed)."""
    kind = request.form.get("kind", "")
    name = " ".join(request.form.get("name", "").split())      # trims and folds extra spaces
    if kind not in KINDS:
        return jsonify(error="Choose Income or Expense first."), 400
    if not name:
        return jsonify(error="Enter a name for the category."), 400
    if len(name) > 40:
        return jsonify(error="Keep the name to 40 characters or fewer."), 400
    existing = db.find_category(kind, name)
    if existing:
        return jsonify(error=f"{existing} is already an {kind.lower()} category.",
                       name=existing), 409
    db.add_category(kind, name)
    return jsonify(kind=kind, name=name, categories=db.categories(kind)), 201
