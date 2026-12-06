import csv

# 1. Read expenses from CSV file


def load_expenses(path):
    expenses = []

    try:
        with open(path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            required_columns = {"date", "category", "description", "amount"}

            if not reader.fieldnames or not required_columns.issubset(
                reader.fieldnames
            ):
                print("Error: CSV file has missing or incorrect headers.")
                return []

            for row in reader:
                try:
                    row["amount"] = float(row["amount"].strip())

                    if row["amount"] < 0:
                        print("Skipping negative expense:", row)
                        continue

                    expenses.append(row)

                except (ValueError, AttributeError):
                    print("Skipping invalid expense:", row)

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except OSError as error:
        print("File error:", error)

    return expenses


# 2. Calculate total spending
def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 3. Calculate totals by category
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


# 4. Find the biggest expense
def biggest_expense(expenses):
    if not expenses:
        return None

    biggest = max(expenses, key=lambda expense: expense["amount"])

    return biggest


# 5. Main program
def main():
    expenses = load_expenses("data/expenses.csv")

    print("\nTOTAL RECORDS:", len(expenses))

    while True:
        print("\n========== PyAnalytics ==========")
        print("1. Show all expenses")
        print("2. Totals by category")
        print("3. Biggest expense")
        print("4. Quit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            print("\nALL EXPENSES")
            print("-" * 65)
            print(f"{'Category':<15} {'Description':<20} {'Amount':>12}")
            print("-" * 65)

            for expense in expenses:
                print(
                    f"{expense['category']:<15} "
                    f"{expense['description']:<20} "
                    f"Rs. {expense['amount']:>9.2f}"
                )

        elif choice == "2":
            print("\nTOTALS BY CATEGORY")
            print("-" * 35)

            category_totals = totals_by_category(expenses)

            for category, amount in category_totals.items():
                print(f"{category:<15} Rs. {amount:>9.2f}")

            print("-" * 35)
            print(f"{'Grand Total':<15} Rs. {total_spent(expenses):>9.2f}")

        elif choice == "3":
            print("\nBIGGEST EXPENSE")
            biggest = biggest_expense(expenses)

            if biggest:
                print("Date:", biggest["date"])
                print("Category:", biggest["category"])
                print("Description:", biggest["description"])
                print(f"Amount: Rs. {biggest['amount']:.2f}")
            else:
                print("No expenses found.")

        elif choice == "4":
            print("\nThank you for using PyAnalytics!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
