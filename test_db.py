from db import add_expense, create_table, get_all, totals_by_category

# Create database table
create_table()

# Add sample expenses
add_expense("2026-12-15", "Food", "Lunch", 120)
add_expense("2026-12-15", "Travel", "Bus", 50)

# Display all expenses
print("\nALL EXPENSES:")
for expense in get_all():
    print(expense)

# Display category totals
print("\nCATEGORY TOTALS:")
for category, total in totals_by_category():
    print(category, ":", total)
