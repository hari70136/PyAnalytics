from storage import load_expenses

expenses, skipped_rows = load_expenses("data/test_expenses.csv")

print("\nVALID RECORDS:", len(expenses))
print("SKIPPED ROWS:", skipped_rows)

print("\nCLEANED DATA:")

for expense in expenses:
    print(expense)
