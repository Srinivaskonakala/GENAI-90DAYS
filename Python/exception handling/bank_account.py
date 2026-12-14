class InsufficientBalanceError(Exception):
    pass
class InvalidAmountError(Exception):
    pass
class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def withdraw(self,amount):
        if amount<=0:
            raise InvalidAmountError("Withdrawal amount must be greater than zero.")
        elif amount>self.balance:
            raise InsufficientBalanceError("Insufficient funds!")
        else:
            self.balance-=amount
            print("Withdrawal successful! Remaining balance is:",self.balance)
    def deposit(self,amount):
        if amount<=0:
            raise InvalidAmountError("Deposit amount must be greater than zero.")
        else:
            self.balance+=amount
            print("Deposit successful! New balance is:",self.balance)
bank=BankAccount(10000)
try:
    amount=int(input("Enter the amount: "))
    transaction_type=input("Enter '1' to withdraw or '2' to deposit money: ")
    if transaction_type.lower()=="1":
        bank.withdraw(amount)
    elif transaction_type.lower()=="2":
        bank.deposit(amount)
    else:
        print("Invalid transaction type! Please enter '1' for withdraw or '2' for deposit money.")
except (InsufficientBalanceError,InvalidAmountError) as e:
    print("Error:", e)