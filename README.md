
# PyAnalytics – Local Automation & Data Processing Hub

PyAnalytics is a Python-based expense tracking and data processing project. It uses SQLite for data storage and Flask to provide a simple web dashboard.

## Features

### Expense Management
- Add new expenses through a web form.
- Store expenses in an SQLite database.
- Prevent duplicate expense entries.
- Validate expense details and amounts.

### Dashboard
- View total expenses.
- View category-wise expense summaries.
- Browse all expense records.
- Filter expenses by month.

### Automated Testing
- Test expense creation.
- Test duplicate prevention.
- Test category-wise totals.
- Test monthly filtering.
- Test invalid amount validation.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Pytest
- Git and GitHub

## Project Structure

```text
PyAnalatics/
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── expenses.html
│   └── add_expense.html
│
├── tests/
│   └── test_db.py
│
├── data/
│   └── expenses.csv
│
├── app.py
├── db.py
├── main.py
├── tracker.py
├── storage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/ashishku11/PyAnalytics.git
```

Move into the project directory:

```bash
cd PyAnalytics
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Start the Flask server:

```bash
python -m flask --app app run
```

Open this URL in your browser:

```text
http://127.0.0.1:5000
```

## Run Automated Tests

Execute:

```bash
python -m pytest -v
```

## Project Learning Goals

This project demonstrates practical use of Python, database integration, web development, data processing, and automated testing.

It is developed step by step as a hands-on learning project.
