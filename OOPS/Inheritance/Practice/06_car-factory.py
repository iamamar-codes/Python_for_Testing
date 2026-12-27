class Car:
    @staticmethod
    def start():
        print("Car Started...")

    @staticmethod
    def stop():
        print("Car stopped...")

class Company(Car):
    def brand(self,brand):
        self.brand=brand
        print(f"Car Brand: {brand}")

class Model(Company):
    def type(self,type):
        self.type=type
        print(f"Car type is: {type}")


c1=Model()
c1.start()
c1.brand("Toyota")
c1.type("Petrol")

