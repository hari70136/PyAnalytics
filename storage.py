import csv
import json

from tracker import Expense

REQUIRED_COLUMNS = {"date", "category", "description", "amount"}


def load_expenses(path="data/expenses.csv"):
    expenses = []

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(
                reader.fieldnames
            ):
                print("Error: CSV file has missing or incorrect headers.")
                return expenses

            for row in reader:
                try:
                    amount = float(row["amount"].strip())

                    if amount < 0:
                        print("Skipping negative expense:", row)
                        continue

                    expense = Expense(
                        row["date"].strip(),
                        row["category"].strip(),
                        row["description"].strip(),
                        amount,
                    )

                    expenses.append(expense)

                except (ValueError, AttributeError):
                    print("Skipping invalid expense:", row)

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except OSError as error:
        print("File error:", error)

    return expenses


def save_expenses(expenses, path="data/expenses.csv"):
    try:
        with open(path, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["date", "category", "description", "amount"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for expense in expenses:
                writer.writerow(
                    {
                        "date": expense.date,
                        "category": expense.category,
                        "description": expense.description,
                        "amount": expense.amount,
                    }
                )

        print("Expenses saved successfully.")

    except OSError as error:
        print("File error:", error)


def export_json(expenses, path="data/expenses_report.json"):
    report = []

    for expense in expenses:
        report.append(
            {
                "date": expense.date,
                "category": expense.category,
                "description": expense.description,
                "amount": expense.amount,
            }
        )

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print("JSON report exported successfully!")

    except OSError as error:
        print("Export error:", error)
