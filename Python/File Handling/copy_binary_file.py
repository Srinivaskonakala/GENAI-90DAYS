with open("mb.jpg","rb") as source:
    data=source.read()
with open("mb_copy.jpg","wb") as destination:
    destination.write(data)
    