with open("student.txt","r") as file:
    print(file.read(5))
    file.seek(0)
    print(file.readline().strip())
    file.seek(0)
    print(file.readlines())
    