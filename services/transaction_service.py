from database.db import get_connection
from datetime import datetime
from services.budget_service import check_budget
import csv


def add_transaction(amount, category, t_type):
    # Validation
    if t_type not in ["income", "expense"]:
        raise ValueError("Type must be 'income' or 'expense'")

    if amount <= 0:
        raise ValueError("Amount must be greater than 0")

    date = datetime.now().strftime("%Y-%m-%d")

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO transactions (amount, category, type, date)
            VALUES (?, ?, ?, ?)
        """, (amount, category, t_type, date))

        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Database error: {e}")
        return

    # 🔥 Budget check (AFTER commit)
    if t_type == "expense":
        _handle_budget_warning(category)

    print("Transaction added successfully.")


def _handle_budget_warning(category):
    result = check_budget(category)

    if not result:
        return

    spent, limit_amount, percent = result

    if percent >= 80:
        print(f"⚠ Warning: {category} spending is {percent:.1f}% of budget!")


def get_all_transactions():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM transactions")
        rows = cursor.fetchall()

        conn.close()
        return rows

    except Exception as e:
        print(f"Error fetching transactions: {e}")
        return []


def export_to_csv():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM transactions")
        rows = cursor.fetchall()

        conn.close()

    except Exception as e:
        print(f"Database error: {e}")
        return

    if not rows:
        print("No data to export.")
        return

    file_path = "data/transactions.csv"

    try:
        with open(file_path, "w", newline="") as file:
            writer = csv.writer(file)

            # Header
            writer.writerow(["ID", "Amount", "Category", "Type", "Date"])

            # Data
            writer.writerows(rows)

        print(f"Data exported successfully to {file_path}")

    except Exception as e:
        print(f"File error: {e}")