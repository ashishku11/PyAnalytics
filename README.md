# PyAnalytics – Local Automation & Data Processing Hub

A Python-based expense tracking and data processing project built step by step.

## Week 1 – Basic Expense Tracker
- Read expense records from CSV.
- Display all expenses.
- Calculate total expenses.
- Calculate category-wise expenses.
- Find the biggest expense.

## Week 2 – Modular & Object-Oriented Programming
- Organized code into separate Python modules.
- Implemented Expense and ExpenseTracker classes.
- Added new expenses.
- Search expenses.
- Validate expense records.
- Export category-wise reports to JSON.

## Week 3 – SQLite Database & Command-Line Interface
- Integrated SQLite database.
- Automatically create the expenses table.
- Import expense records from CSV.
- Skip invalid CSV records.
- Prevent duplicate expenses.
- Add new expenses through the command line.
- Display all database records.
- Generate category-wise expense summaries.
- Filter summaries by month.
- Use argparse for command-line commands.

## Project Structure

```text
PyAnalytics/
├── data/
│   └── expenses.csv
├── main.py
├── tracker.py
├── db.py
├── storage.py
├── report.json
├── .gitignore
└── README.md
```

## Technologies Used
- Python
- SQLite
- CSV
- JSON
- Object-Oriented Programming
- argparse
- Git & GitHub

## How to Run

Import CSV data:

```bash
python main.py import data/expenses.csv
```

Add a new expense:

```bash
python main.py add
```

Display all expenses:

```bash
python main.py list
```

Show category-wise summary:

```bash
python main.py summary
```

Show monthly summary:

```bash
python main.py summary --month 2026-12
```

View available commands:

```bash
python main.py --help
```

## Week 3 Progress

- [x] SQLite database integration
- [x] CSV import
- [x] Duplicate prevention
- [x] Invalid row handling
- [x] List all expenses
- [x] Category-wise summary
- [x] Monthly summary
- [x] Add expense
- [x] Command-line interface

## Project Status

Week 1, Week 2 and Week 3 completed.