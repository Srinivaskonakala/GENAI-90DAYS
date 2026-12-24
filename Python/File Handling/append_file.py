with open("student.txt","a") as file:
    data=file.write("I am learning python.")

with open("student.txt","r") as file:
    data=file.read()
    print(data)