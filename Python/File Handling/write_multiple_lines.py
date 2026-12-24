students=["Srinivas","Chandu","Ajay"]
with open("student.txt","w+") as file:
    for student in students:
        file.write(student+"\n")
    file.seek(0)
    print(file.read())