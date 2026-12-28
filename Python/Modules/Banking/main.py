import deposit
import withdraw
import balance

current_balance = 5000

while True:
    print("\n===== BANKING APPLICATION =====")

    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter deposit money: "))
        current_balance = deposit.deposit(amount,current_balance)
    elif choice == 2:
        amount = float(input("Enter withdrawal money: "))
        current_balance = withdraw.withdraw(amount,current_balance)
    elif choice == 3:
        balance.check_balance(current_balance)
    elif choice == 4:
        print("Thank you for using our banking application!")
        break
    else:
        print("Invalid choice! Please try again.")