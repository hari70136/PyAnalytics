
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, url_for

import db


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="pyanalytics-week4-local",
        DATABASE=db.DB_NAME,
    )

    if test_config:
        app.config.update(test_config)

    database = app.config["DATABASE"]
    db.create_table(database)

    @app.route("/")
    def index():
        totals = db.totals_by_category(database)
        expenses = db.get_all(database)

        total_spent = sum(total for _, total in totals)

        return render_template(
            "index.html",
            totals=totals,
            expenses=expenses,
            total_spent=total_spent,
        )

    @app.route("/expenses")
    def expenses():
        month = request.args.get("month", "").strip()

        if month:
            try:
                datetime.strptime(month, "%Y-%m")
            except ValueError:
                flash("Month must use YYYY-MM format.", "error")
                return redirect(url_for("expenses"))

        all_expenses = db.get_all(database)

        if month:
            all_expenses = [
                expense
                for expense in all_expenses
                if expense[1].startswith(month)
            ]

        return render_template(
            "expenses.html",
            expenses=all_expenses,
            month=month,
        )

    @app.route("/add", methods=["GET", "POST"])
    def add():
        if request.method == "POST":
            date = request.form.get("date", "").strip()
            category = request.form.get("category", "").strip().title()
            description = request.form.get("description", "").strip()
            amount_text = request.form.get("amount", "").strip()

            try:
                datetime.strptime(date, "%Y-%m-%d")

                if not category or not description:
                    raise ValueError

                amount = float(amount_text)

                if amount <= 0:
                    raise ValueError

            except ValueError:
                flash(
                    "Please enter valid details and an amount greater than zero.",
                    "error",
                )
                return redirect(url_for("add"))

            db.add_expense(
                date,
                category,
                description,
                amount,
                database,
            )

            flash("Expense added successfully!", "success")
            return redirect(url_for("expenses"))

        return render_template("add.html")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
