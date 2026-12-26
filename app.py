
from flask import Flask, render_template, request, redirect, url_for, flash
import db


app = Flask(__name__)
app.secret_key = "pyanalytics-development-key"

db.create_table()


@app.route("/")
def dashboard():
    categories = db.totals_by_category()

    total_spent = sum(
        row["total"] for row in categories
    )

    return render_template(
        "index.html",
        categories=categories,
        total_spent=total_spent
    )


@app.route("/expenses")
def expenses():
    month = request.args.get("month", "").strip()

    try:
        expense_list = db.get_all(month if month else None)
    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("expenses"))

    return render_template(
        "expenses.html",
        expenses=expense_list,
        selected_month=month
    )


@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():
    if request.method == "POST":
        date = request.form.get("date")
        category = request.form.get("category")
        description = request.form.get("description")
        amount = request.form.get("amount")

        try:
            added = db.add_expense(
                date,
                category,
                description,
                amount
            )

            if added:
                flash("Expense added successfully!", "success")
            else:
                flash("This expense already exists.", "error")

            return redirect(url_for("expenses"))

        except ValueError as error:
            flash(str(error), "error")

    return render_template("add_expense.html")


if __name__ == "__main__":
    app.run(debug=True)
