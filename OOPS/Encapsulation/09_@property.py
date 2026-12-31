class Person:
    def __init__(self):
        self.__name=""
    @property
    def dataAccess(self):
        return self.__name
    @dataAccess.setter
    def dataAccess(self,val):
        self.__name=val

p1=Person()
p1.dataAccess="Amar"
res=p1.dataAccess
print(res)


class Car:
    def __init__(self):
        self.brand=""
    @property
    def carBrand(self):
        return self.brand
    @carBrand.setter
    def carBrand(self,val):
        self.brand=val

p1=Car()
p1.dataAccess="Nisan"
res=p1.dataAccess
print(res)