print("Welcome to ATM")
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Change PIN")
print("5. Exit")
class ATM:
    def __init__(self,balance=10000,pin=1234):
        self.__balance=balance
        self.__pin=pin
    def check_balance(self):
        if int(input("Enter your PIN:"))==self.__pin:
            print("Your balance is:",self.__balance)
        else:
            print("Incorrect PIN")
    def deposit(self,amount):
        if int(input("Enter your PIN:"))==self.__pin:
            if amount>0:
                self.__balance+=amount
                print("Amount deposited successfully")
                print("Your new balance is:",self.__balance)
            else:
                 print("Invalid Amount")
        else:
            print("Incorrect PIN")
    def withdraw(self,amount):
        if int(input("Enter your PIN:"))==self.__pin:
            if amount<=0:
                print("Invalid amount")
            elif amount<=self.__balance:
                self.__balance-=amount
                print("Withdrawal Successful")
                print("Your new balance is:",self.__balance)
            else:
                print("Insufficient Balance")
        else:
            print("Incorrect PIN")

    def change_pin(self,old_pin,new_pin):
        if old_pin==self.__pin:
            if 1000<=new_pin<=9999:
                self.__pin=new_pin
                print("PIN changed successfully")
            else:
                print("PIN must contain exactly 4 digits")
        else:
            print("Incorrect PIN")
    def exit(self):
        print("Thank you for using ATM")

atm=ATM()
while True:
    print("\nWelcome to ATM")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Change PIN")
    print("5. Exit")
    choice=input("Enter your choice: ")
    if choice=="1":
        atm.check_balance()
    elif choice=="2":
        atm.deposit(int(input("Enter amount to deposit:")))
    elif choice=="3":
        atm.withdraw(int(input("Enter amount to withdraw:")))
    elif choice=="4":
        atm.change_pin(int(input("Enter old PIN:")), int(input("Enter new PIN:")))
    elif choice=="5":
        atm.exit()
        break
    else:
        print("Invalid Choice")