##------- Private(.__) data -----------------##
class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def display(self):
        print(f"Person name is {self.__name} and age is {self.__age}")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

p1= Person(name,age)
p1.display()