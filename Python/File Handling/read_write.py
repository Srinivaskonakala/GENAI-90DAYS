with open("student.txt","r+") as file:
    print(file.read())
    file.seek(0)
    file.write("Welcome")
    file.seek(0)
    print(file.read())