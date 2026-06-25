expenses=[
    {"amount":100,"category":"Food","description":"pizza","date":"2024-06-01"},
    {"amount":50,"category":"Transport","description":"bus ticket","date":"2024-06-02"},
    {"amount":200,"category":"Entertainment","description":"movie tickets","date":"2024-06-03"},
    {"amount":75,"category":"Utilities","description":"electricity bill","date":"2024-06-04"},
    {"amount":150,"category":"Groceries","description":"weekly shopping","date":"2024-06-05"},
    {"amount":300,"category":"Health","description":"gym membership","date":"2024-06-06"},
    {"amount":120,"category":"Food","description":"burger","date":"2024-06-07"},
    {"amount":80,"category":"Transport","description":"taxi fare","date":"2024-06-08"},
    {"amount":250,"category":"Entertainment","description":"concert tickets","date":"2024-06-09"},  
    {"amount":90,"category":"Utilities","description":"water bill","date":"2024-06-10"}
]
def add_expense():
    while True:
        amount=float(input("Enter amount: "))
        if amount>0:
            break
        else:
            print("Amount Must be positive ")
            print("Enter again ")

    category=input("Enter category: ")
    description=input("Enter description: ")
    date=input("Enter date (YYYY-MM-DD): ")
    expense={"amount":amount,
             "category":category,
             "description":description,
             "date":date}
    expenses.append(expense)
    print("Expense added succesfully ")

def view_expenses():
    if not expenses:
        print("No expenses to show.")
        return
    for expense in expenses:
        print("=" * 30)
        print(f"Amount: {expense['amount']}")
        print(f"Category: {expense['category']}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")
        print("=" * 30)

def total_expenses():
    total=0
    for expense in expenses:
        total+=expense["amount"]
    print(f"Total Expenses : {total}")

def category_breakdown():
    breakdown={}
    for expense in expenses:
        category=expense["category"]
        amount=expense["amount"]
        if category in breakdown:
            breakdown[category]+=amount
        else:
            breakdown[category]=amount
    print("\n" + "="*30)
    print("      CATEGORY BREAKDOWN")
    print("="*30)

    for category, total in breakdown.items():
        print(f"{category:<15} : {total}")

    print("="*30)

def main():
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category Breakdown")
        print("5. Exit")

        choice=input("Enter your choice (1-5): ")
        if choice=="1":
            add_expense()
        elif choice=="2":
            view_expenses()
        elif choice=="3":
            total_expenses()
        elif choice=="4":
            category_breakdown()
        elif choice=="5":
            print("Exiting ...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")
main()



