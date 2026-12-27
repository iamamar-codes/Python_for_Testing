class vehical:
    def start(self):
        print("Vehicale is started")
class Car(vehical):
    def drive(self):
        print("Drive the car")
class Bike(vehical):
    def ride(self):
        print("Bike Riding")

v1=vehical()
v1.start()

c1=Car()
c1.start()
c1.drive()

b1=Bike()
b1.start()
b1.ride()