class Employee:
    # def __init__(self):
    #     self.__id=0
    #     self.__name=""
    #     self.__sal=0
    def setter(self,id,name,sal):
        self.__id=id
        self.__name=name
        self.__sal=sal
    def getter(self):
        print(f"Employee ID:{self.__id}")
        print(f"Employee Name:{self.__name}")
        print(f"Employee Salary:{self.__sal}")

emp=Employee()

id=int(input("Enter ID: "))
name=input("Enter name: ")
sal=int(input("Enter sal: "))

emp.setter(id,name,sal)
emp.getter()
