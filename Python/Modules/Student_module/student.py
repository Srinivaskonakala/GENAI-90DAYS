def display():
    name = input("Enter your name: ")
    roll_no = input("Enter your roll number: ")
    college = input("Enter your college: ")
    marks = float(input("Enter marks: "))

    print("\n----- Student Details -----")
    print("Name :",name)
    print("Roll number: ",roll_no)
    print("College: ",college)
    print("Marks: ",marks)

if __name__ == "__main__":
    display()