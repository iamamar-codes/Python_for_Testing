class Employee:
    def __init__(self,role,dept,sal):
        self.role=role
        self.dept=dept
        self.sal=sal
    def showDetails(self):
        print(f"Role is: {self.role}")
        print(f"Department is: {self.dept}")
        print(f"Salary is: {self.sal}")

class Engineer(Employee):
    def __init__(self,name,age):
        super().__init__("dev","IT",40000)
        self.name=name
        self.age=age
        print(self.name)
        print(self.age)


e1=Engineer("Amar",24)
e1.showDetails()