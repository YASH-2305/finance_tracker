from datetime import datetime
from database.db import get_connection


def category_analysis():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        WHERE type='expense'
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return data


def calculate_balance():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='income'")
    income = cursor.fetchone()[0] or 0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='expense'")
    expense = cursor.fetchone()[0] or 0

    conn.close()

    balance = income - expense
    return income, expense, balance


def monthly_summary():
    conn = get_connection()
    cursor = conn.cursor()

    current_month = datetime.now().strftime("%Y-%m")

    # Income
    cursor.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE type='income' AND date LIKE ?
    """, (f"{current_month}%",))
    income = cursor.fetchone()[0] or 0

    # Expense
    cursor.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE type='expense' AND date LIKE ?
    """, (f"{current_month}%",))
    expense = cursor.fetchone()[0] or 0

    conn.close()

    savings = income - expense
    return income, expense, savings


def generate_insights():
    conn = get_connection()
    cursor = conn.cursor()

    # Total income
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='income'")
    income = cursor.fetchone()[0] or 0

    # Total expense
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type='expense'")
    expense = cursor.fetchone()[0] or 0

    # Top category
    cursor.execute("""
        SELECT category, SUM(amount) as total
        FROM transactions
        WHERE type='expense'
        GROUP BY category
        ORDER BY total DESC
        LIMIT 1
    """)
    result = cursor.fetchone()

    conn.close()

    if result:
        top_category, top_amount = result
    else:
        top_category, top_amount = "N/A", 0

    # Savings rate
    savings_rate = 0
    if income > 0:
        savings_rate = ((income - expense) / income) * 100

    # 🔥 Smart recommendations
    recommendations = []

    if top_amount > 0:
        recommendations.append(f"High spending on {top_category}")

    if savings_rate < 20:
        recommendations.append("Increase savings")

    if savings_rate > 50:
        recommendations.append("Great savings habit")

    return {
        "top_category": top_category,
        "top_amount": top_amount,
        "savings_rate": savings_rate,
        "recommendations": recommendations
    }