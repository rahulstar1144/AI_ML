class Employee:
    company="ITC"
    name="Default name"
    def show(self):
        print(f"The name of the employee is {self.name} and the salary is {self.company}")


#INHERITANCE
class Programmer(Employee):
    company ="ITC Infotech"
    def showLanguag(self):
        print(f"The name is {self.company} and he is good with {self.langauge} language")

c=Employee()
d=Programmer()
c.name="rahul"
c.salary=100000
c.show()
d.show()
print(c.company, d.company)
