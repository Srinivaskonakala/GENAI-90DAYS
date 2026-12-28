def withdraw(amount,current_balance):
    if amount <= 0:
        print("Please enter a valid amount.")
    elif amount > current_balance:
        print("Insufficient balance!")
    else:
        current_balance += amount
        print("Please collect your cash.")
        print("Withdrawal successful!")

    print(current_balance)