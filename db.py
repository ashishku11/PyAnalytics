import sqlite3
import csv
from datetime import datetime
from contextlib import contextmanager


DB_PATH = "expenses.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount >= 0),
                UNIQUE(date, category, description, amount)
            )
        """)


def validate_expense(date, category, description, amount):
    date = date.strip()
    category = category.strip().title()
    description = description.strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(amount)
    except (ValueError, TypeError):
        raise ValueError("Invalid date or amount.")

    if not category or not description:
        raise ValueError("Category and description are required.")

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    return date, category, description, amount


def add_expense(date, category, description, amount):
    date, category, description, amount = validate_expense(
        date, category, description, amount
    )

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

    return cursor.rowcount == 1


def get_all():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT * FROM expenses
            ORDER BY date, id
        """).fetchall()

    return [dict(row) for row in rows]


def totals_by_category(month=None):
    query = """
        SELECT category, SUM(amount) AS total
        FROM expenses
    """

    params = ()

    if month:
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            raise ValueError("Month must be in YYYY-MM format.")

        query += " WHERE date LIKE ?"
        params = (month + "%",)

    query += " GROUP BY category ORDER BY category"

    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()

    return {row["category"]: row["total"] for row in rows}


def import_csv(path):
    imported = 0
    skipped = 0
    duplicates = 0

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "date", "category", "description", "amount"
        }

        if not reader.fieldnames or not required_columns.issubset(
            set(reader.fieldnames)
        ):
            raise ValueError("CSV file has incorrect columns.")

        for row in reader:
            try:
                date, category, description, amount = validate_expense(
                    row["date"],
                    row["category"],
                    row["description"],
                    row["amount"]
                )

                added = add_expense(
                    date, category, description, amount
                )

                if added:
                    imported += 1
                else:
                    duplicates += 1

            except (ValueError, TypeError, AttributeError, KeyError):
                skipped += 1

    return imported, duplicates, skipped