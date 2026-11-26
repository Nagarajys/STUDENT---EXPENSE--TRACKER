print("STUDENT EXPENSE AND BUDGET TRACKER")
from expense_tracker import ExpenseTracker

tracker = ExpenseTracker()
tracker.load_data()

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
    print("9.Save data")
    print("10.Clear all data")
    print("11.Exit")

    choice = input("ENTER YOUR CHOICE PLEASE:")
    match choice:
        case "1":
            tracker.set_budget()
        case "2":
            tracker.add_expense()
        case "3":
            tracker.view_expenses()
        case "4":
            tracker.calculate_total_expenses()
        case "5":
            tracker.check_budget_status()
        case "6":
            tracker.highest_expense()
        case "7":
            tracker.search_expenses()
        case "8":
            tracker.category_summary()
        case "9":
            tracker.save_data()
        case "10":
            tracker.clear_all_data()
        case "11":
            print("Thank you for using Expense Tracker!")
            break
        case _:
            print("Invalid choice")
