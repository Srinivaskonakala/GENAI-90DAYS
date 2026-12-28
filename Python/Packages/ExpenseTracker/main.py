from expenses.tracker import add_expense,show_expenses,total_expenses

add_expense("Food",500)
add_expense("Room",1500)
add_expense("Travel",5000)
add_expense("Shopping",10000)

print("All expenses:")
show_expenses()

print("Total Expenses:",total_expenses())