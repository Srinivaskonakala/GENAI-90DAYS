products = {}

def add_product(name,quantity):
    if quantity <= 0:
        print(name,"Have Invalid quantity")
        return
        

    if name in products:
        products[name] += quantity

    else:
        products[name] = quantity

    print(name,"added successfully")

def remove_product(name):
    if name in products:
        del products[name]
        print(name,"removed")
    else:
        print(name,"not found")

def display_products():
    print("Inventory:")

    for name,quantity in products.items():
        print(name,":",quantity)