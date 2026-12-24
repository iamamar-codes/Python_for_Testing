##------- Private(.__) data -----------------##
class Person:
    def __init__(self,name,age):
        self._name=name
        self._age=age
    def display(self):
        print(f"Person name is {self._name} and age is {self._age}")

p1= Person("Amar", 24)
p1.display()