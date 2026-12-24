def add_student():
    name=input("Enter your name: ")
    age=int(input("Enter your age: "))
    course=input("Enter your course: ")
    with open("student_details.txt","a") as file:
        file.write(f"{name},{age},{course})\n")
    print("Student details added successfully.")
def display_students():
    try:
        with open("student_details.txt","r") as  file:
            print("\nStudent Details:")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No student records found.")

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice=input("Enter your choice: ")
    if choice=="1":
        add_student()
    elif choice=="2":
        display_students()
    elif choice=="3":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter a valid choice.")