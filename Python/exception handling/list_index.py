try:
    numbers=[10,20,30,40,50]
    index=int(input("Enter the index number: "))
    print("The number at index",index,"is",numbers[index])
except (ValueError,IndexError):
    print("Invalid input! Please enter a valid index number.")
    