from storage import load_expenses, append_expense, save_report_json


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date:<12} "
            f"{self.category:<15} "
            f"{self.description:<25} "
            f"₹{self.amount:>8.2f}"
        )


class ExpenseTracker:

    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.expenses = []
        self.load()

    def load(self):
        data, skipped = load_expenses(self.csv_path)

        self.expenses = [
            Expense(
                row["date"],
                row["category"],
                row["description"],
                row["amount"]
            )
            for row in data
        ]

        print(f"Expenses loaded: {len(self.expenses)}")
        print(f"Invalid rows skipped: {skipped}")

    def show_all(self):
        if not self.expenses:
            print("No expenses found.")
            return

        print("\nDate         Category        Description               Amount")
        print("-" * 75)

        for expense in self.expenses:
            print(expense)

    def total_spent(self):
        return sum(expense.amount for expense in self.expenses)

    def totals_by_category(self):
        totals = {}

        for expense in self.expenses:
            category = expense.category
            totals[category] = totals.get(category, 0) + expense.amount

        return totals

    def biggest_expense(self):
        if not self.expenses:
            return None

        return max(self.expenses, key=lambda expense: expense.amount)

    def add_expense(self, date, category, description, amount):
        expense = Expense(date, category, description, amount)

        if not date.strip() or not category.strip() or not description.strip():
            print("All fields are required.")
            return

        if expense.amount < 0:
            print("Amount cannot be negative.")
            return

        append_expense(self.csv_path, expense)
        self.expenses.append(expense)

        print("Expense added successfully.")

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        results = [
            expense for expense in self.expenses
            if keyword in expense.description.lower()
        ]

        return results

    def export_report(self):
        category_totals = self.totals_by_category()

        save_report_json("report.json", category_totals)

        print("Report exported successfully to report.json.")