balance=10000
class InsufficientFundsError(Exception):
    pass
try:
    amount=int(input("Enter the amount to withdraw:"))
    if amount>balance:
        raise InsufficientFundsError("Insufficient funds!")
    balance-=amount
    print("Withdrawal successful! Remaining balance is:",balance)

except InsufficientFundsError as e:
    print("Error:",e)