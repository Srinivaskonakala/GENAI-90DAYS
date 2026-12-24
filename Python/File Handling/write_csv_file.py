import csv
data=[
    ["Name","Age","Course"],
    ["Srinivas",21,"Python"],
    ["Chandu",22,"Java"]
]
with open("student.csv","w+",newline="") as file:
    writer=csv.writer(file)
    writer.writerows(data)
    file.seek(0)
    reader=csv.reader(file)
    for row in reader:
        print(row)
