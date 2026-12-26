import argparse
import sqlite3

from tracker import ExpenseTracker


def main():

    parser = argparse.ArgumentParser(
        description="PyAnalytics Expense Tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from a CSV file"
    )

    import_parser.add_argument("path")

    # Add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary",
        help="Show category-wise expense summary"
    )

    summary_parser.add_argument(
        "--month",
        help="Filter expenses by month (YYYY-MM)"
    )

    # List command
    subparsers.add_parser(
        "list",
        help="Show all expenses"
    )

    args = parser.parse_args()

    tracker = ExpenseTracker()

    try:

        if args.command == "import":

            imported, duplicates, skipped = (
                tracker.import_expenses(args.path)
            )

            print("\nCSV Import Completed")
            print(f"New expenses imported: {imported}")
            print(f"Duplicates skipped: {duplicates}")
            print(f"Invalid rows skipped: {skipped}")

        elif args.command == "add":

            print("\nEnter Expense Details")

            date = input("Date (YYYY-MM-DD): ")
            category = input("Category: ")
            description = input("Description: ")
            amount = input("Amount: ")

            added = tracker.add_expense(
                date, category, description, amount
            )

            if added:
                print("Expense added successfully.")
            else:
                print("This expense already exists.")

        elif args.command == "summary":

            tracker.show_summary(args.month)

        elif args.command == "list":

            tracker.show_all()

    except FileNotFoundError:
        print("Error: CSV file not found. Check the file path.")

    except ValueError as error:
        print(f"Error: {error}")

    except (sqlite3.Error, OSError) as error:
        print(f"Database or file error: {error}")


if __name__ == "__main__":
    main()