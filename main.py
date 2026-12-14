from storage import export_json, load_expenses, save_expenses
from tracker import Expense, ExpenseTracker


def main():
    tracker = ExpenseTracker()

    # Load existing CSV expenses
    expenses = load_expenses()

    for expense in expenses:
        tracker.add_expense(expense)

    print("\nTOTAL RECORDS:", len(tracker.expenses))

    while True:
        print("\n========== PyAnalytics ==========")
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Add new expense")
        print("5. Save expenses")
        print("6. Search expenses")
        print("7. Export JSON report")
        print("8. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print("\nALL EXPENSES")
            print("-" * 65)

            if not tracker.expenses:
                print("No expenses found.")
            else:
                tracker.show_expenses()

        elif choice == "2":
            print("\nTOTALS BY CATEGORY")
            print("-" * 35)

            for category, amount in tracker.totals_by_category().items():
                print(f"{category:<15} Rs. {amount:>9.2f}")

            print("-" * 35)
            print(f"Grand Total: Rs. {tracker.total_spent():.2f}")

        elif choice == "3":
            print("\nBIGGEST EXPENSE")

            biggest = tracker.biggest_expense()

            if biggest:
                print(biggest)
            else:
                print("No expenses found.")

        elif choice == "4":
            print("\nADD NEW EXPENSE")

            date = input("Enter date (YYYY-MM-DD): ").strip()
            category = input("Enter category: ").strip()
            description = input("Enter description: ").strip()

            try:
                amount = float(input("Enter amount: ").strip())

                if not date or not category or not description:
                    print("All fields are required.")

                elif amount < 0:
                    print("Amount cannot be negative.")

                else:
                    expense = Expense(date, category, description, amount)
                    tracker.add_expense(expense)
                    print("Expense added successfully.")

            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "5":
            save_expenses(tracker.expenses)

        elif choice == "6":
            keyword = input("Enter category or description to search: ").strip().lower()

            results = [
                expense
                for expense in tracker.expenses
                if keyword
                and (
                    keyword in expense.category.lower()
                    or keyword in expense.description.lower()
                )
            ]

            print("\nSEARCH RESULTS")

            if results:
                for expense in results:
                    print(expense)
            else:
                print("No matching expenses found.")

        elif choice == "7":
            export_json(tracker.expenses)

        elif choice == "8":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Select 1 to 8.")


if __name__ == "__main__":
    main()
