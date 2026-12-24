##------- Private(.__) data -----------------##
class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def display(self):
        print(f"Person name is {self.__name} and age is {self.__age}")

p1= Person("Amar", 24)
p1.display()