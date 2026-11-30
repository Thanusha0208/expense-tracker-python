
# Personal Expense Tracker

# Store expenses in a list
expenses = []

# Function to add an expense
def add_expense(category, amount):
    expense = {
        "category": category,
        "amount": amount
    }
    expenses.append(expense)
    print("Expense added successfully!")


# Function to display all expenses
def display_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\nEXPENSE DETAILS")

    for expense in expenses:
        print("Category:", expense["category"])
        print("Amount: Rs.", expense["amount"])
        print("-------------------")


# Function to calculate total expenses
def calculate_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# Function to calculate category-wise expenses
def category_total(category):
    total = 0

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            total += expense["amount"]

    return total


# Sample expenses
add_expense("Food", 200)
add_expense("Travel", 150)
add_expense("Shopping", 500)
add_expense("Food", 100)

# Display all expenses
display_expenses()

# Display total spending
print("\nTotal Expenses: Rs.", calculate_total())

# Display category-wise spending
print("Food Expenses: Rs.", category_total("Food"))
print("Travel Expenses: Rs.", category_total("Travel"))
print("Shopping Expenses: Rs.", category_total("Shopping"))
