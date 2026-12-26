import csv
import json
import os


def load_expenses(path):
    expenses = []
    skipped = 0

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    date = row["date"].strip()
                    category = row["category"].strip().title()
                    description = row["description"].strip()
                    amount = float(row["amount"].strip())

                    if not date or not category or not description or amount < 0:
                        raise ValueError

                    expenses.append({
                        "date": date,
                        "category": category,
                        "description": description,
                        "amount": amount
                    })

                except (ValueError, TypeError, KeyError, AttributeError):
                    skipped += 1

    except FileNotFoundError:
        print("CSV file not found.")

    return expenses, skipped


def append_expense(path, expense):
    file_exists = os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as file:
        fieldnames = ["date", "category", "description", "amount"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(path) == 0:
            writer.writeheader()

        writer.writerow({
            "date": expense.date,
            "category": expense.category,
            "description": expense.description,
            "amount": expense.amount
        })


def save_report_json(path, category_totals):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(category_totals, file, indent=4)