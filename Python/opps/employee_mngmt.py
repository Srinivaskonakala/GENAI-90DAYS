class Employee:
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary
class Manager(Employee):
    def __init__(self,name,id,salary,dept):
        super().__init__(name,id,salary)
        self.dept=dept
    def display(self):
        print("Name:",self.name)
        print("ID:",self.id)
        print("Salary:",self.salary)
        print("Department:",self.dept)
manager1=Manager("Srinu",101,50000,"HR")
manager1.display()