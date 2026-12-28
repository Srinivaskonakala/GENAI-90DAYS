expenses = []

def add_expense(description,amount):
    expenses.append({
        "description":description,
        "amount":amount
    })

def show_expenses():
    for expense in expenses:
        print(expense["description"],expense["amount"])

def total_expenses():

    total = 0

    for expense in expenses:
        total += expense["amount"]
    return total
