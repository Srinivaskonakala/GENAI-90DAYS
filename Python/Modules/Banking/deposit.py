def deposit(amount,current_balance):
    if amount <= 0:
        print("Please enter a valid amount.")
        return current_balance
    current_balance += amount
    print("Amount deposited successfully!")

    print(current_balance)
