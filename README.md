# Personal Finance Tracker

A console-based personal finance management application built with Python.

## Features

- Add income transactions
- Add expense transactions
- View current balance
- View transaction history
- Generate financial reports
- Save transactions to JSON
- Load transactions from JSON
- Input validation for transaction amounts

## Project Structure

```text
finance_tracker/

├── main.py
├── transaction.py
├── account.py
├── data_loader.py
├── report_generator.py
├── transactions.json
├── README.md
└── .gitignore
```

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON Data Storage
- Exception Handling
- Modular Architecture

## Classes

### Transaction

Stores information about a financial transaction.

Attributes:

- amount
- category
- transaction_type
- date

### Account

Manages transactions and financial calculations.

Methods:

- add_transaction()
- get_transactions()
- get_income()
- get_expenses()
- get_balance()

## How to Run

1. Clone the repository

```bash
git clone <repository-url>
```

2. Open the project folder

```bash
cd finance_tracker
```

3. Run the application

```bash
python main.py
```

## Learning Goals

This project was built to practice:

- Python fundamentals
- Classes and Objects
- File handling
- JSON serialization
- Functions and modules
- Data validation
- Software project structure

## Future Improvements

- SQLite database integration
- Expense analytics
- Category management
- Charts and visualizations
- FastAPI backend
- Web interface

