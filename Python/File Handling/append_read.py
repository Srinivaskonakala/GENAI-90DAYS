with open("student.txt","a+") as file:
    file.write("\nI am learning python.")
    file.seek(0)
    print(file.read())