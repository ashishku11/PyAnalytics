from tracker import ExpenseTracker


CSV_PATH = "data/expenses.csv"


def main():

    tracker = ExpenseTracker(CSV_PATH)

    while True:

        print("\n========== EXPENSE TRACKER ==========")
        print("1. Show all expenses")
        print("2. Total expenses")
        print("3. Totals by category")
        print("4. Biggest expense")
        print("5. Add expense")
        print("6. Search expense")
        print("7. Export report")
        print("8. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            tracker.show_all()

        elif choice == "2":
            print(f"\nTotal Expenses: ₹{tracker.total_spent():.2f}")

        elif choice == "3":
            totals = tracker.totals_by_category()

            print("\nCategory-wise Expenses")
            print("-" * 35)

            for category, amount in totals.items():
                print(f"{category:<20} ₹{amount:.2f}")

        elif choice == "4":
            biggest = tracker.biggest_expense()

            if biggest:
                print("\nBiggest Expense:")
                print(biggest)
            else:
                print("No expenses found.")

        elif choice == "5":
            print("\nEnter Expense Details")

            date = input("Date (YYYY-MM-DD): ")
            category = input("Category: ")
            description = input("Description: ")
            amount = input("Amount: ")

            try:
                amount = float(amount)

                tracker.add_expense(
                    date,
                    category,
                    description,
                    amount
                )

            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == "6":
            keyword = input("Enter description keyword: ")

            results = tracker.search_expenses(keyword)

            if results:
                print("\nSearch Results")
                print("-" * 75)

                for expense in results:
                    print(expense)
            else:
                print("No matching expenses found.")

        elif choice == "7":
            tracker.export_report()

        elif choice == "8":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()