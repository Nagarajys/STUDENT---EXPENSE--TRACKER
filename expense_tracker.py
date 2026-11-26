import json
from functools import wraps
import logging

logging.basicConfig(
    filename="tracker.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def require_budget(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        if self.budget <= 0:
            print("Please set a valid budget first!")
            return
        return func(self, *args, **kwargs)

    return wrapper


class ExpenseTracker:
    def __init__(self):
        self.budget = 0
        self.expenses = []

    def set_budget(self):
        try:
            self.budget = int(input("Enter your budget:"))
            if self.budget <= 0:
                print("Budget Must be greater than zero")
                return
            print(f"Your budget is:{self.budget}")
            self.save_data()
            logging.info("Budget set successfully")
        except ValueError as error:
            logging.exception("An error occurred")
            print("Invalid input please enter a valid number!")

    @require_budget
    def add_expense(self):
        amount = int(input("enter your amount:"))
        category = input("enter your category:")
        description = input("enter your description:")
        date = input("enter your date:")

        dictionary = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": date,
        }
        self.expenses.append(dictionary)
        logging.info("Expense added successfully")
        self.save_data()
        print(self.expenses)

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found")
        else:
            for expense in self.expenses:
                print(
                    f"Amount: {expense['amount']}, Category: {expense['category']}, Description: {expense['description']}, Date: {expense['date']}"
                )

    def calculate_total_expenses(self):
        amounts = list(map(lambda expense: expense["amount"], self.expenses))
        total = sum(amounts)
        print(f"total expenses:{total}")

    def check_budget_status(self):
        total = sum(expense["amount"] for expense in self.expenses)
        if total < self.budget:
            print("within budget")
            remaining = self.budget - total
            print(f"remaining budget:{remaining}")
        elif total == self.budget:
            print("budget is fully used")
        else:
            print("budget exceeded")

    def highest_expense(self):
        if not self.expenses:
            print("no expense found")
            return
        highest = max(self.expenses, key=lambda expense: expense["amount"])
        print(f"highest expense:{highest['amount']}")

    def search_expenses(self):
        search = input("enter a required category")
        found = False
        for expense in self.expenses:
            if expense["category"] == search.lower():
                print(
                    f"amount: {expense['amount']}, category: {expense['category']}, description{expense['description']},date{expense['date']}"
                )
                found = True

        if not found:
            print("no expense found")

    def category_summary(self):
        summary = {}
        for expense in self.expenses:
            category = expense["category"]
            if category in summary:
                summary[category] = summary[category] + expense["amount"]
            else:
                summary[category] = expense["amount"]

        print("category summary:")
        for category, amount in summary.items():
            print(f"{category}:{amount}")

    def save_data(self):
        data = {"budget": self.budget, "expenses": self.expenses}
        with open("tracker_data.json", "w") as file:
            json.dump(data, file, indent=4)
        logging.info("Data saved successfully")
        print("Datas saved successfully!")

    def load_data(self):
        try:
            with open("tracker_data.json", "r") as file:
                data = json.load(file)

                self.budget = data["budget"]
                self.expenses = data["expenses"]
            logging.info("An error occurred")
            print("Data loaded successfully!")

        except FileNotFoundError:
            logging.warning("No saved data file found")
            print("No saved data found. Starting fresh!")

    def clear_all_data(self):
        confirm = input("Are you sure to clear all data permanently:(Yes/no):")
        if confirm.lower() == "yes":
            self.budget = 0
            self.expenses = []
            self.save_data()
            print("All  data cleared successfully")
        else:
            print("Operation cancelled!")
