# Personal Expense Tracker

A command-line based **Personal Expense Tracker** developed using Python and SQLite. This application allows users to record, manage, view, and analyse their daily expenses.

## Features

- **Add Expenses:** Record expense category, name, amount, and date.
- **View Expenses:** Display all stored expense records.
- **Delete Expenses:** Delete previous expense records.
- **Category-wise Summary:** Calculate total spending in each category.
- **Multiple Expense Entry:** Add multiple expenses without restarting the program.
- **Data Storage:** Store expense records permanently using SQLite.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SQLite | Database management |
| SQL | Database operations |
| VS Code | Development environment |

## Project Structure

```text
personal-expense-tracker-p1/
│
├── tracker.py/
│   └── main.py
│
├── expenses.db
│
└── README.md
```

## Database Structure

The project uses an SQLite database named `expenses.db`.

It contains a table named `expenses` with the following columns:

| Column | Data Type | Description |
|---|---|---|
| category | TEXT | Expense category |
| expense_name | TEXT | Name of the expense |
| expense_amount | INT | Amount spent |
| expense_date | TIMESTAMP | Date of the expense |

## Author

**Priyanshi**

Project: Personal Expense Tracker  
Language: Python  
Database: SQLite