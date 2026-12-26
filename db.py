
import sqlite3
import csv
import math
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager


DB_PATH = Path(__file__).resolve().parent / "expenses.db"


@contextmanager
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def create_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                UNIQUE(date, category, description, amount)
            )
        """)


def validate_expense(date, category, description, amount):
    date = (date or "").strip()
    category = (category or "").strip().title()
    description = (description or "").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")

    if not category:
        raise ValueError("Category cannot be empty.")

    if not description:
        raise ValueError("Description cannot be empty.")

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        raise ValueError("Amount must be a valid number.")

    if not math.isfinite(amount) or amount < 0:
        raise ValueError("Amount must be a valid non-negative number.")

    return date, category, description, amount


def add_expense(date, category, description, amount):
    date, category, description, amount = validate_expense(
        date, category, description, amount
    )

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        return cursor.rowcount > 0


def get_all(month=None):
    with get_connection() as connection:
        if month:
            try:
                datetime.strptime(month, "%Y-%m")
            except ValueError:
                raise ValueError("Month must be in YYYY-MM format.")

            return connection.execute("""
                SELECT * FROM expenses
                WHERE date LIKE ?
                ORDER BY date DESC, id DESC
            """, (month + "%",)).fetchall()

        return connection.execute("""
            SELECT * FROM expenses
            ORDER BY date DESC, id DESC
        """).fetchall()


def totals_by_category(month=None):
    with get_connection() as connection:
        if month:
            try:
                datetime.strptime(month, "%Y-%m")
            except ValueError:
                raise ValueError("Month must be in YYYY-MM format.")

            return connection.execute("""
                SELECT category, SUM(amount) AS total
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY total DESC
            """, (month + "%",)).fetchall()

        return connection.execute("""
            SELECT category, SUM(amount) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
        """).fetchall()


def import_csv(file_path):
    imported = 0
    duplicates = 0
    skipped = 0

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                added = add_expense(
                    row.get("date"),
                    row.get("category"),
                    row.get("description"),
                    row.get("amount")
                )

                if added:
                    imported += 1
                else:
                    duplicates += 1

            except (ValueError, TypeError, AttributeError):
                skipped += 1

    return imported, duplicates, skipped


if __name__ == "__main__":
    create_table()
    print("Database ready.")
