"""The model of the Budget Tracker (Milestone 2): every SQL statement in the app
lives in this file. The pages never see SQL; app.py asks BudgetDB, and BudgetDB
asks the database. UseDatabase is the context manager from Pset 9 (the book's DBcm)."""
import os
import sqlite3
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))   # the BASE fix (Pset 6): the app runs from any folder
DATA = os.path.join(BASE, "data")
DB = os.path.join(BASE, "budget.sqlite3")            # made the first time BudgetDB opens it

KINDS = ("Income", "Expense")


class UseDatabase:
    """with UseDatabase(path) as cursor: connects at the top of the with, and
    commits and closes at its end, every time."""

    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.conn = sqlite3.connect(self.path)
        self.cursor = self.conn.cursor()
        return self.cursor

    def __exit__(self, exc_type, exc_value, traceback):
        self.conn.commit()
        self.cursor.close()
        self.conn.close()


# Pattern: Facade (Meeting 10). BudgetDB is the app's one door to the database:
# app.py calls add, transactions, recent, totals, by_category, monthly, categories,
# find_category and add_category, and never sees SQL.
class BudgetDB:
    """One simple interface over the transactions and categories tables."""

    def __init__(self, path=DB):
        self.path = path
        with UseDatabase(self.path) as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id       INTEGER PRIMARY KEY,
                    date     TEXT    NOT NULL,   -- yyyy-mm-dd, so text order is date order
                    kind     TEXT    NOT NULL,   -- 'Income' or 'Expense'
                    category TEXT    NOT NULL,
                    amount   REAL    NOT NULL
                )
            """)
            # Categories live in their own table, so one can be made before any
            # transaction uses it. NOCASE: "rent" and "Rent" are the same category.
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS categories (
                    id   INTEGER PRIMARY KEY,
                    kind TEXT NOT NULL,                  -- 'Income' or 'Expense'
                    name TEXT NOT NULL COLLATE NOCASE,
                    UNIQUE (kind, name)
                )
            """)
            # Every category already used by a transaction is listed too
            # (this fills the table for a database built before it existed).
            cursor.execute("""
                INSERT OR IGNORE INTO categories (kind, name)
                SELECT DISTINCT kind, category FROM transactions
            """)

    def add(self, date, kind, category, amount):
        """One transaction in, for good. Values travel beside the SQL, never inside it."""
        with UseDatabase(self.path) as cursor:
            cursor.execute(
                "INSERT INTO transactions (date, kind, category, amount) VALUES (?, ?, ?, ?)",
                (date, kind, category, round(amount, 2)),
            )
            cursor.execute("INSERT OR IGNORE INTO categories (kind, name) VALUES (?, ?)",
                           (kind, category))

    def categories(self, kind):
        """The names of one side's categories, A to Z: what the form's dropdown lists."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("SELECT name FROM categories WHERE kind = ? ORDER BY name",
                           (kind,))
            return [name for (name,) in cursor.fetchall()]

    def find_category(self, kind, name):
        """The stored name if this side already has the category (any upper/lower case), else None."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("SELECT name FROM categories WHERE kind = ? AND name = ?",
                           (kind, name))
            row = cursor.fetchone()
        return row[0] if row else None

    def add_category(self, kind, name):
        """A new category for one side, ready for the form before any transaction uses it."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("INSERT OR IGNORE INTO categories (kind, name) VALUES (?, ?)",
                           (kind, name))

    def count(self):
        """How many transactions the database holds."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("SELECT COUNT(*) FROM transactions")
            return cursor.fetchone()[0]

    def transactions(self, kind=None):
        """Every transaction, newest first, as (date, kind, category, amount) tuples.
        Give kind ('Income' or 'Expense') to keep only that side."""
        with UseDatabase(self.path) as cursor:
            if kind:
                cursor.execute("""
                    SELECT date, kind, category, amount FROM transactions
                    WHERE kind = ?
                    ORDER BY date DESC, id DESC
                """, (kind,))
            else:
                cursor.execute("""
                    SELECT date, kind, category, amount FROM transactions
                    ORDER BY date DESC, id DESC
                """)
            return cursor.fetchall()

    def recent(self, limit=5):
        """The newest few transactions, as (date, kind, category, amount) tuples."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("""
                SELECT date, kind, category, amount FROM transactions
                ORDER BY date DESC, id DESC
                LIMIT ?
            """, (limit,))
            return cursor.fetchall()

    def totals(self):
        """(total income, total expenses, budget left): Milestone 1's question 1, in SQL."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("""
                SELECT COALESCE(SUM(CASE WHEN kind = 'Income'  THEN amount END), 0),
                       COALESCE(SUM(CASE WHEN kind = 'Expense' THEN amount END), 0)
                FROM transactions
            """)
            income, expense = cursor.fetchone()
        return round(income, 2), round(expense, 2), round(income - expense, 2)

    def by_category(self, kind="Expense"):
        """(category, total) for one side, largest first: Milestone 1's question 2, in SQL."""
        with UseDatabase(self.path) as cursor:
            cursor.execute("""
                SELECT category, ROUND(SUM(amount), 2) AS total
                FROM transactions
                WHERE kind = ?
                GROUP BY category
                ORDER BY total DESC
            """, (kind,))
            return cursor.fetchall()

    def monthly(self):
        """Income, expense and money left per month, oldest first, as
        (month, income, expense, left) tuples: Milestone 1's question 3.
        The rows come through the adapter, so the pandas code from Milestone 1 runs on them."""
        return monthly_summary(load_db(self.path))


# Pattern: Adapter (Meeting 10). load_db turns the database's rows into the table
# Milestone 1's pandas code expects (the columns of data/data_csv.csv: Date, Type,
# Category, Amount), so the notebook's monthly comparison works on the new store.
def load_db(path=DB):
    """Every transaction as a pandas table with columns Date, Type, Category, Amount."""
    with UseDatabase(path) as cursor:
        cursor.execute("SELECT date, kind, category, amount FROM transactions")
        rows = cursor.fetchall()
    df = pd.DataFrame(rows, columns=["Date", "Type", "Category", "Amount"])
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def monthly_summary(df):
    """Milestone 1's question 3, from the notebook: one row per month with its
    income, expense and what was left. Takes the adapter's table."""
    if df.empty:
        return []
    df = df.assign(Month=df["Date"].dt.to_period("M"))
    monthly = (df.pivot_table(index="Month", columns="Type", values="Amount",
                              aggfunc="sum", fill_value=0)
                 .reindex(columns=list(KINDS), fill_value=0)
                 .round(2))
    monthly["Left"] = (monthly["Income"] - monthly["Expense"]).round(2)
    return [(month.strftime("%B %Y"), float(row.Income), float(row.Expense), float(row.Left))
            for month, row in monthly.iterrows()]
