class Car:
    def __init__(self,type):
        self.type=type
        print(type)

    @staticmethod
    def start():
        print("Car is Starting....")

    @staticmethod
    def stop():
        print("Car is stop...")

class Type(Car):
    def __init__(self,type,name):
        super().__init__(type)
        self.name=name
        print(name)

t1=Type("Petrol","Fortuner")
t1.start()