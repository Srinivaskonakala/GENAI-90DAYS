with open("student.txt","w") as file:
    display=file.write("Hello Srinivas!")
with open("student.txt","r") as file:
    data=file.read()
    print(data)