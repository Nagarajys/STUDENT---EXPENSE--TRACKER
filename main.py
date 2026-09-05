print("STUDENT EXPENSE AND BUDGET TRACKER")
budget = 0
expenses = []
def set_budget():
    global budget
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
            if expense['amount']>highest['amount']:
                highest = expense
        print(f"highest expense:{highest['amount']}")
        
        
def search_expenses():
    search = input("enter a required category")
    found = False
    for expense in expenses:
        if expense['category'].lower() ==search.lower():
            print(f"amount: {expense['amount']}, category: {expense['category']}, description{expense['description']},date{expense['date']}")
            found =True
            
    if not found:
            print("no expense found")
            
def category_summary():
    summary = {}
    for expense in expenses:
        category = expense["category"]
        if category in summary:
            summary[category] = summary[category] + expense["amount"]
        else:
             summary[category] = expense["amount"]
             
    print("category summary:")
    for category,amount in summary.items():
            print(f"{category}:{amount}")
            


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
        set_budget()
    elif choice  == "2":
        add_expense()
    elif choice =="3":
        view_expenses()
    elif choice  =="4":
        calculate_total_expenses()
    elif choice =="5":
        check_budget_status()
    elif choice =="6":
        highest_expense()
    elif choice =="7":
        search_expenses()
    elif choice =="8":
        category_summary()
    elif choice == "9":
        print("Thank you for using Student Expense and Budget Tracker!")
        break
    else:
        print("invali choice!")
        
                  
              
            
        
             

