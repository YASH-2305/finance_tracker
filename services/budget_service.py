from database.db import get_connection


def set_budget(category, limit_amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO budgets (category, limit_amount)
        VALUES (?, ?)
        ON CONFLICT(category) DO UPDATE SET limit_amount=excluded.limit_amount
    """, (category, limit_amount))

    conn.commit()
    conn.close()

    print(f"Budget set for {category}: {limit_amount}")


def check_budget(category):
    conn = get_connection()
    cursor = conn.cursor()

    # Get budget
    cursor.execute("SELECT limit_amount FROM budgets WHERE category = ?", (category,))
    result = cursor.fetchone()

    if not result:
        conn.close()
        return None

    limit_amount = result[0]

    # Get expense total
    cursor.execute("""
        SELECT SUM(amount) FROM transactions
        WHERE category = ? AND type = 'expense'
    """, (category,))
    spent = cursor.fetchone()[0] or 0

    conn.close()

    percentage = (spent / limit_amount) * 100 if limit_amount > 0 else 0

    return spent, limit_amount, percentage