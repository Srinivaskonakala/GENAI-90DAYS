try:
    a = float(input("Enter the numerator: "))
    b = float(input("Enter the denominator: "))
    result = a / b
    
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")