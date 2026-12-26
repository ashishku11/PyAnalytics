
import csv
import pprint


# Step 1: Load expenses from CSV
def load_expenses(path):
    expenses = []

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses


# Step 2: Calculate total expenses
def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# Step 3: Calculate category-wise expenses
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


# Step 4: Find the biggest expense
def biggest_expense(expenses):
    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    return highest


# Step 5: Display all expenses
def show_all(expenses):
    print("\n--- All Expenses ---")

    for expense in expenses:
        print(
            f"{expense['date']:<12}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"₹{expense['amount']:>10.2f}"
        )


# Step 6: Main menu
def main():
    data = load_expenses("data/expenses.csv")

    while True:
        print("\n====== PyAnalytics Expense Tracker ======")
        print("1. Show all expenses")
        print("2. Total expenses")
        print("3. Totals by category")
        print("4. Biggest expense")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_all(data)

        elif choice == "2":
            print("\nTotal Expenses: ₹", total_spent(data))

        elif choice == "3":
            category_totals = totals_by_category(data)

            print("\n--- Expenses by Category ---")

            for category, amount in category_totals.items():
                print(f"{category:<15} ₹{amount:>10.2f}")

        elif choice == "4":
            biggest = biggest_expense(data)

            print("\n--- Biggest Expense ---")
            pprint.pprint(biggest)

        elif choice == "5":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
