print("STUDENT EXPENSE AND BUDGET TRACKER")


class ExpenseTracker:
    def __init__(self):
        self.budget = 0
        self.expenses = []

    def set_budget(self):
        self.budget = int(input("Enter your budget:"))
        print(f"Your budget is:{self.budget}")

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
        total = sum(expense["amount"] for expense in self.expenses)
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
        else:
            highest = self.expenses[0]
            for expense in self.expenses:
                if expense["amount"] > highest["amount"]:
                    highest = expense
                print(f"highest expense:{highest['amount']}")

    def search_expenses(self):
        search = input("enter a required category")
        found = False
        for expense in self.expenses:
            if expense["category"].lower() == search.lower():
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


tracker = ExpenseTracker()

while True:
    print("\n ====STUDENT EXPENSE AND BUDGET TRACKER====")
    print("1.set budget")
    print("2.add expense")
    print("3.view expenses")
    print("4.calculate total expense")
    print("5.check budget status")
    print("6.highest expense")
    print("7.search expense")
    print("8.category summary")
    print("9.exit")

    choice = input("ENTER YOUR CHOICE PLEASE:")
    if choice == "1":
        tracker.set_budget()
    elif choice == "2":
        tracker.add_expense()
    elif choice == "3":
        tracker.view_expenses()
    elif choice == "4":
        tracker.calculate_total_expenses()
    elif choice == "5":
        tracker.check_budget_status()
    elif choice == "6":
        tracker.highest_expense()
    elif choice == "7":
        tracker.search_expenses()
    elif choice == "8":
        tracker.category_summary()
    elif choice == "9":
        print("Thank you for using Student Expense and Budget Tracker!")
        break
    else:
        print("invalid choice!")
