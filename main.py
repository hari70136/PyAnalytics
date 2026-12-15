import argparse
from datetime import datetime

import db
from tracker import Expense, ExpenseTracker


def main():
    parser = argparse.ArgumentParser(
        description="PyAnalytics SQLite Expense Management System"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Import CSV command
    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("path")

    # Summary command
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month", help="Filter by YYYY-MM")

    # List command
    subparsers.add_parser("list")

    # Add expense command
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--date", required=True)
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)

    args = parser.parse_args()

    db.create_table()
    tracker = ExpenseTracker(db)

    if args.command == "import":
        db.import_csv(args.path)

    elif args.command == "list":
        print("\nALL EXPENSES")
        tracker.show_expenses()

    elif args.command == "summary":
        if args.month:
            try:
                datetime.strptime(args.month, "%Y-%m")
            except ValueError:
                parser.error("Month must use YYYY-MM format.")

            year, month = args.month.split("-")
            results = db.monthly_summary(int(month), int(year))
        else:
            results = tracker.database.totals_by_category()

        print("\nCATEGORY TOTALS")

        if results:
            for category, total in results:
                print(f"{category}: Rs. {total:.2f}")
        else:
            print("No expenses found.")

    elif args.command == "add":
        try:
            datetime.strptime(args.date, "%Y-%m-%d")
        except ValueError:
            parser.error("Date must use YYYY-MM-DD format.")

        if not args.category.strip() or not args.description.strip():
            parser.error("Category and description cannot be empty.")

        if args.amount < 0:
            parser.error("Amount cannot be negative.")

        expense = Expense(
            args.date,
            args.category.strip().title(),
            args.description.strip(),
            args.amount,
        )

        tracker.add_expense(expense)


if __name__ == "__main__":
    main()
