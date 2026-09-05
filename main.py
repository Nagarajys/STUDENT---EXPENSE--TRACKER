print("STUDENT EXPENSE AND BUDGET TRACKER")
budget = 0
expenses = []
def set_budget():
    budget = int(input("enter your budget:"))
    print(budget)
    
def add_expense():
    amount = int(input("enter your amount:"))
    category = input("enter your category:")
    description  = input("enter your description:")
    date = input("enter your date:")
    
    dictionary = {"amount": amount,
                  "category": category,
                  "description": description,
                  "date": date}
    expenses.append(dictionary)
    print(expenses)
def view_expenses():
    if not expenses:
        print("No expenses found")
    else:
        for expense in expenses:
            print(f"Amount: {expense['amount']}, Category: {expense['category']}, Description: {expense['description']}, Date: {expense['date']}")
total = 0
def calculate_total_expenses():
    total  = sum(expense['amount']for expense in expenses)
    print(f"total expenses:{total}")
    
def check_budget_status():
        total  = sum(expense['amount']for expense in expenses)
        if total < budget:
            print("within budget")
            remaining = budget-total
            print(f"remaining budget:{remaining}")
        elif total ==budget:
            print("budget is fully used")
        elif total>budget:
            print("budget exceeded")
def highest_expense():
    if not expenses:
        print("no expense found")
    else:
        highest = expenses[0]
        for expense in expenses:
            if expense['amount']>highest:
                highest = expense
        print(f"highest expense:{highest['amount']}")
            
        
             

