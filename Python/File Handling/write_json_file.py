import json
student={
    "Name":"Srinivas",
    "Age":21,
    "Course":"Python"
}
with open("student.json","w+") as file:
    json.dump(student,file,indent=4)
    file.seek(0)
    print(json.load(file))