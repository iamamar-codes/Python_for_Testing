class Person:
    def __init__(self,name,age):
        self._name=name
        self._age=age

class Student(Person):
    def __init__(self,name,age):
        super().__init__(name,age)

    def display(self):
        print(f"Student name is {self._name} and age is {self._age}")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

s1=Student(name,age)
s1.display()