
import db


class ExpenseTracker:

    def __init__(self):
        db.create_table()

    def import_expenses(self, path):
        return db.import_csv(path)

    def add_expense(self, date, category, description, amount):
        return db.add_expense(
            date, category, description, amount
        )

    def get_expenses(self):
        return db.get_all()

    def get_category_totals(self, month=None):
        return db.totals_by_category(month)

    def show_all(self):
        expenses = self.get_expenses()

        if not expenses:
            print("No expenses found.")
            return

        print("\nID   Date         Category        Description               Amount")
        print("-" * 80)

        for expense in expenses:
            print(
                f"{expense['id']:<5}"
                f"{expense['date']:<13}"
                f"{expense['category']:<16}"
                f"{expense['description']:<26}"
                f"₹{expense['amount']:>8.2f}"
            )

    def show_summary(self, month=None):
        rows = self.get_category_totals(month)

        if month:
            print(f"\nExpense Summary for {month}")
        else:
            print("\nTotal Expense Summary")

        print("-" * 40)

        if not rows:
            print("No expenses found.")
            return

        totals = {
            row["category"]: row["total"]
            for row in rows
        }

        for category, amount in totals.items():
            print(f"{category:<20} ₹{amount:.2f}")

        total = sum(totals.values())

        print("-" * 40)
        print(f"{'Total':<20} ₹{total:.2f}")
