import csv
import json

from tracker import Expense

REQUIRED_COLUMNS = {"date", "category", "description", "amount"}


def load_expenses(path="data/expenses.csv"):
    expenses = []
    skipped_rows = 0

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(
                reader.fieldnames
            ):
                print("Error: CSV file has missing or incorrect headers.")
                return expenses, skipped_rows

            for row in reader:
                try:
                    if not row or not any(
                        str(value or "").strip() for value in row.values()
                    ):
                        skipped_rows += 1
                        continue

                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip().title()
                    description = (row.get("description") or "").strip()
                    amount_text = (row.get("amount") or "").strip()

                    if not date or not category or not description:
                        skipped_rows += 1
                        continue

                    amount = float(amount_text)

                    if amount < 0:
                        skipped_rows += 1
                        continue

                    expense = Expense(date, category, description, amount)

                    expenses.append(expense)

                except (ValueError, TypeError, AttributeError):
                    skipped_rows += 1

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except OSError as error:
        print("File error:", error)

    return expenses, skipped_rows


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

        print("Expenses saved successfully!")

    except OSError as error:
        print("File error:", error)


def export_json(expenses, path="data/report.json"):
    category_totals = {}

    for expense in expenses:
        category = expense.category
        category_totals[category] = category_totals.get(category, 0) + expense.amount

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(category_totals, file, indent=4)

        print("Category report exported successfully!")

    except OSError as error:
        print("Export error:", error)
