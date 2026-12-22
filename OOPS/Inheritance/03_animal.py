class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def sound(self):
        print("Bow Bow")
d=Dog()
d.sound()
d.eat()