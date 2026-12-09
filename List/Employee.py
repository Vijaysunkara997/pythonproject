class Employee:
#     company = "HP"
#
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#
#     def getsalary(self):
#         return self.salary, self.name
#
#
# e = Employee("John", 5000)
# e1 = Employee("Bob", 9000)
# e3 = Employee("Jane", 8000)
# e4 = Employee("Alice", 7000)
#
# print(e.getsalary())
# print(e1.getsalary())
# print(e3.getsalary())
# print(e4.company)

     def __init__(self,name,salary,bond):
        self.name=name
        self.salary=salary
        self.bond=bond
     def CSE(self):
         return self.salary,self.name,self.bond
     def getinfo(self):
         return (f"the employee name is{self.name},is salary is {self.salary},and his bond is{self.bond} years")

E1=Employee("Emmanuel",10000,7000)
print(E1.CSE())
print(E1.getinfo())
