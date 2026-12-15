import argparse

from db import (
    add_expense,
    create_table,
    get_all,
    import_csv,
    monthly_summary,
    totals_by_category,
)


def main():
    parser = argparse.ArgumentParser(
        description="PyAnalytics Expense Management System"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Import CSV command
    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("path")

    # Show all expenses command
    subparsers.add_parser("list")

    # Category summary command
    subparsers.add_parser("summary")

    # Monthly summary command
    month_parser = subparsers.add_parser("monthly")
    month_parser.add_argument("--month", type=int, required=True)
    month_parser.add_argument("--year", type=int, required=True)

    # Add expense command
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--date", required=True)
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)

    args = parser.parse_args()

    create_table()

    if args.command == "import":
        import_csv(args.path)

    elif args.command == "list":
        print("\nALL EXPENSES")

        for expense in get_all():
            print(expense)

    elif args.command == "summary":
        print("\nCATEGORY TOTALS")

        for category, total in totals_by_category():
            print(f"{category}: Rs. {total:.2f}")

    elif args.command == "monthly":
        if not 1 <= args.month <= 12:
            parser.error("Month must be between 1 and 12.")

        print("\nMONTHLY SUMMARY")

        results = monthly_summary(args.month, args.year)

        if results:
            for category, total in results:
                print(f"{category}: Rs. {total:.2f}")
        else:
            print("No expenses found for this month.")

    elif args.command == "add":
        if args.amount < 0:
            parser.error("Amount cannot be negative.")

        add_expense(
            args.date,
            args.category.strip().title(),
            args.description.strip(),
            args.amount,
        )


if __name__ == "__main__":
    main()
