"""SQLite data layer for the Expense Tracker."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path

import pandas as pd

DB_PATH = Path(__file__).parent / "expenses.db"

CATEGORIES = [
    "Food", "Transport", "Rent", "Shopping", "Entertainment",
    "Health", "Education", "Bills", "Other",
]


@contextmanager
def get_connection():
    """Open a connection, commit on success, always close."""
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    """Create tables if they don't exist."""
    with get_connection() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL CHECK (amount > 0),
                description TEXT
            )"""
        )
        conn.execute(
            """CREATE TABLE IF NOT EXISTS budgets (
                month TEXT PRIMARY KEY,   -- format YYYY-MM
                amount REAL NOT NULL CHECK (amount > 0)
            )"""
        )


def add_expense(date, category, amount, description=""):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
            (str(date), category, float(amount), description.strip()),
        )


def get_expenses():
    """Return all expenses as a DataFrame (newest first)."""
    with get_connection() as conn:
        df = pd.read_sql_query(
            "SELECT id, date, category, amount, description FROM expenses "
            "ORDER BY date DESC, id DESC",
            conn,
        )
    df["date"] = pd.to_datetime(df["date"])
    return df


def delete_expense(expense_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM expenses WHERE id = ?", (int(expense_id),))


def set_budget(month, amount):
    """Insert or update the budget for a month (YYYY-MM)."""
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO budgets (month, amount) VALUES (?, ?) "
            "ON CONFLICT(month) DO UPDATE SET amount = excluded.amount",
            (month, float(amount)),
        )


def get_budget(month):
    """Return the budget for a month, or None if not set."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT amount FROM budgets WHERE month = ?", (month,)
        ).fetchone()
    return row[0] if row else None
