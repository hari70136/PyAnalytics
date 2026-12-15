class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.description} | Rs. {self.amount:.2f}"
        )


class ExpenseTracker:
    def __init__(self, database):
        self.database = database

    def add_expense(self, expense):
        self.database.add_expense(
            expense.date,
            expense.category,
            expense.description,
            expense.amount,
        )

    def show_expenses(self):
        for row in self.database.get_all():
            expense = Expense(
                row[1],
                row[2],
                row[3],
                row[4],
            )
            print(expense)

    def total_spent(self):
        return sum(total for _, total in self.database.totals_by_category())

    def totals_by_category(self):
        return dict(self.database.totals_by_category())

    def biggest_expense(self):
        expenses = self.database.get_all()

        if not expenses:
            return None

        biggest = max(expenses, key=lambda row: row[4])

        return Expense(
            biggest[1],
            biggest[2],
            biggest[3],
            biggest[4],
        )
