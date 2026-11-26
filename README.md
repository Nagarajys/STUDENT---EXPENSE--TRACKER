# Student Expense & Budget Tracker

A Python-based console application for managing student expenses and budgets.

## 📌 About the Project

Student Expense & Budget Tracker is a Python-based application designed to help students and individuals manage their daily expenses and monthly budgets.

It provides a simple menu-driven interface that allows users to record expenses, monitor their spending, calculate totals, and keep track of their budgets.

The application also uses JSON for data storage, allowing users to retain their records between sessions.

## 👥 Who Can Use This Application?

- Students who want to manage their daily expenses.
- Individuals who want to track personal spending.
- Beginners who want to explore a Python-based expense management application.

## 🚀 Features

- Set and manage budgets.
- Add new expenses with amount, category, description, and date.
- View all recorded expenses.
- Calculate total expenses.
- Check budget status and remaining balance.
- Find the highest expense.
- Search expenses by category.
- View category-wise expense summaries.
- Automatically save and load data using JSON.
- Clear all saved data with user confirmation.
- Record application activities and errors using logging.
- Menu-driven interface using match-case.

## 🛠️ Technologies & Python Concepts Used

**Programming Language:**

- Python

**Concepts Implemented:**

- Object-Oriented Programming (OOP)
- Classes and Objects
- Lists and Dictionaries
- Functions and Methods
- Loops and Conditional Statements
- Exception Handling
- File Handling
- JSON Serialization and Deserialization
- Modules and Imports
- Decorators
- Lambda Functions
- Map Function
- Context Managers
- Logging
- Unit Testing
- Match-Case Statements

## 📂 Project Structure

```text
Student-Expense-Tracker/
│
├── expense_tracker.py
├── main.py
├── test_expense_tracker.py
├── README.md
├── tracker_data.json
└── tracker.log
```

- `main.py` – Runs the application and handles the menu.
- `expense_tracker.py` – Contains the ExpenseTracker class and its methods.
- `test_expense_tracker.py` – Contains unit tests.
- `tracker_data.json` – Stores budget and expense information.
- `tracker.log` – Records application events and errors.
- `README.md` – Project documentation.

The `__pycache__` and `.vscode` folders contain Python and editor-related files.

## ▶️ How to Run

1. Install Python 3.10&#x20;
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run:

```bash
python main.py
```

## 🧪 Running Unit Tests

Run:

```bash
python -m unittest test_expense_tracker.py -v
```

## 💾 Data Storage

The application uses JSON to store budget and expense information.

Previously saved information is automatically loaded when the application starts.

Users can also clear all saved information through the application menu.

## 🔮 Future Improvements

- Edit or delete individual expenses.
- Develop a graphical user interface.
- Generate monthly expense reports.
- Add charts for visual spending analysis.
- Integrate database storage.

## 🎯 Project Goal

The goal of this project is to apply Python programming concepts through practical implementation and develop a foundation for building larger software applications.
