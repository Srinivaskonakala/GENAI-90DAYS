with open("student.txt","w+") as file:
    file.write("Hello Srinivas!")
    file.seek(0)
    print(file.read())