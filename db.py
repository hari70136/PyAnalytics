import sqlite3

from storage import load_expenses

DB_NAME = "expenses.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    try:
        with connect_db() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT NOT NULL,
                    amount REAL NOT NULL
                )
            """)
        print("Database and table ready!")

    except sqlite3.Error as error:
        print("Database error:", error)


def add_expense(date, category, description, amount):
    try:
        with connect_db() as conn:
            conn.execute(
                """
                INSERT INTO expenses (date, category, description, amount)
                VALUES (?, ?, ?, ?)
                """,
                (date, category, description, amount),
            )
        print("Expense added successfully!")

    except sqlite3.Error as error:
        print("Database error:", error)


def get_all():
    try:
        with connect_db() as conn:
            cursor = conn.execute(
                """
                SELECT id, date, category, description, amount
                FROM expenses
                ORDER BY id
                """
            )
            return cursor.fetchall()

    except sqlite3.Error as error:
        print("Database error:", error)
        return []


def totals_by_category():
    try:
        with connect_db() as conn:
            cursor = conn.execute(
                """
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
                ORDER BY category
                """
            )
            return cursor.fetchall()

    except sqlite3.Error as error:
        print("Database error:", error)
        return []


def monthly_summary(month, year):
    try:
        with connect_db() as conn:
            cursor = conn.execute(
                """
                SELECT category, SUM(amount)
                FROM expenses
                WHERE strftime('%m', date) = ?
                AND strftime('%Y', date) = ?
                GROUP BY category
                ORDER BY category
                """,
                (f"{month:02d}", str(year)),
            )
            return cursor.fetchall()

    except sqlite3.Error as error:
        print("Database error:", error)
        return []


def import_csv(path):
    try:
        expenses, skipped_rows = load_expenses(path)

        if not expenses and skipped_rows == 0:
            print("No expenses found to import.")
            return

        with connect_db() as conn:
            existing = conn.execute(
                """
                SELECT date, category, description, amount
                FROM expenses
                """
            ).fetchall()

            existing_records = set(existing)
            imported = 0

            for expense in expenses:
                record = (
                    expense.date,
                    expense.category,
                    expense.description,
                    expense.amount,
                )

                if record in existing_records:
                    continue

                conn.execute(
                    """
                    INSERT INTO expenses
                    (date, category, description, amount)
                    VALUES (?, ?, ?, ?)
                    """,
                    record,
                )

                existing_records.add(record)
                imported += 1

        print("Imported records:", imported)
        print("Skipped invalid rows:", skipped_rows)

    except (OSError, ValueError, sqlite3.Error) as error:
        print("Import error:", error)


if __name__ == "__main__":
    create_table()
