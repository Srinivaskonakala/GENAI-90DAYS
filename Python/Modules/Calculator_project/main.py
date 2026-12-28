import operation as ops

print("----- Calculator -----")

n1=float(input("Enter first number: "))
n2=float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice=int(input("Enter your choice: "))

if choice == 1:
    print("Result:",ops.add(n1,n2))
elif choice == 2:
    print("Result:",ops.sub(n1,n2))
elif choice == 3:
    print("Result:",ops.mul(n1,n2))
elif choice == 4:
    print("Result:",ops.div(n1,n2))
else:
    print("Invalid choice")