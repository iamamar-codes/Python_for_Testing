class Animal:
    def sound(self):
        print("Animal sound")
class Cat(Animal):
    def sound(self):
        print("Meow Meow")
c1=Cat()
c1.sound()