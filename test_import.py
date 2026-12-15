from db import create_table, get_all, import_csv

create_table()

import_csv("data/expenses.csv")

print("\nDATABASE RECORDS:")

for expense in get_all():
    print(expense)

print("\nTOTAL DATABASE RECORDS:", len(get_all()))
