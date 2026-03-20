                               Personal Finance Tracker

A command-line based Personal Finance Tracker built using Python and SQLite.  
It helps users manage transactions, track budgets, and generate financial insights with smart recommendations.

---

     Features

- Add income and expense transactions
- View all transactions
- Calculate balance (income, expense, savings)
- Monthly summary
- Category-wise spending analysis
- Budget tracking with warning alerts
- Smart financial insights & recommendations
- Export transactions to CSV

---

   Tech Stack

- Python
- SQLite
- SQL (aggregation queries)

---

    Project Structure


finance_tracker/
│
├── main.py
├── config.py
├── .gitignore
│
├── database/
│ ├── db.py
│ └── models.py
│
├── services/
│ ├── transaction_service.py
│ ├── analytics_service.py
│ └── budget_service.py


---

   How to Run

```bash
python main.py



--- Financial Insights ---
Top Category: food (450.0)
Savings Rate: 91.0%


--- Smart Recommendations ---
 High spending on food
 Great savings habit


--- Key Learnings  ----

Modular backend architecture using services

SQL-based data aggregation

Budget tracking logic

Clean project structuring for scalability




👨‍💻 Author

Yash Bhoir


---

   After adding README

Run:

```bash
git add README.md
git commit -m "Added README"
git push
