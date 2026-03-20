from database.models import create_tables
from services.transaction_service import (
    add_transaction,
    get_all_transactions,
    export_to_csv
)
from services.analytics_service import (
    calculate_balance,
    monthly_summary,
    category_analysis,
    generate_insights
)
from services.budget_service import set_budget


def menu():
    print("\n--- Personal Finance Tracker ---")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. View Balance")
    print("4. Monthly Summary")
    print("5. Category Analysis")
    print("6. Insights")
    print("7. Export to CSV")
    print("8. Exit")
    print("9. Set Budget")


def main():
    create_tables()

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category (food, rent, etc.): ")
                t_type = input("Enter type (income/expense): ").lower()

                add_transaction(amount, category, t_type)

            except Exception as e:
                print(f"Error: {e}")

        elif choice == "2":
            transactions = get_all_transactions()

            if not transactions:
                print("No transactions found.")
            else:
                print("\nID | Amount | Category | Type | Date")
                print("-" * 50)
                for t in transactions:
                    print(f"{t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]}")

        elif choice == "3":
            income, expense, balance = calculate_balance()

            print("\n--- Balance Summary ---")
            print(f"Total Income : {income}")
            print(f"Total Expense: {expense}")
            print(f"Balance      : {balance}")

        elif choice == "4":
            income, expense, savings = monthly_summary()

            print("\n--- Monthly Summary ---")
            print(f"Income  : {income}")
            print(f"Expense : {expense}")
            print(f"Savings : {savings}")

        elif choice == "5":
            data = category_analysis()

            if not data:
                print("No expense data available.")
            else:
                print("\n--- Category-wise Spending ---")
                for category, amount in data:
                    print(f"{category} : {amount}")

        elif choice == "6":
            insights = generate_insights()

            print("\n--- Financial Insights ---")
            print(f"Top Category: {insights['top_category']} ({insights['top_amount']})")
            print(f"Savings Rate: {insights['savings_rate']:.1f}%")

            print("\n--- Smart Recommendations ---")
            for rec in insights["recommendations"]:
                print(f"💡 {rec}")

        elif choice == "7":
            export_to_csv()

        elif choice == "8":
            print("Exiting...")
            break

        elif choice == "9":
            try:
                category = input("Enter category: ")
                limit_amount = float(input("Enter budget amount: "))
                set_budget(category, limit_amount)
            except Exception as e:
                print(f"Error: {e}")

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()