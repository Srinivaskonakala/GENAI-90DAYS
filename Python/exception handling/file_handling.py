try:
    with open("student.txt","r") as file:
        content=file.read()
        print(content)
        
except FileNotFoundError:
    print("Error: The file 'student.txt' was not found.")
finally:
    print("File operation completed.")