import json
with open("student.json","r") as file:
    data=json.load(file)
    print(data)
    print(data["Name"])
    print(data["Age"])
    print(data["Course"])