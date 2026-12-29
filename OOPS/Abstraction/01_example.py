from abc import ABC, abstractmethod

class cal(ABC):
    @abstractmethod
    def add(selfs,a,b):
        pass
    def sub(selfs,a,b):
        pass
    def mul(selfs,a,b):
        pass
    def div(selfs,a,b):
        pass

class BA_cal(cal):
    def add(self,a,b):
        print(a+b)
    def sub(self,a,b):
        print(a-b)
    def mul(self,a,b):
        print(a*b)
    def div(self,a,b):
        print(a/b)

ob=BA_cal()
ob.add(10,20)
ob.sub(20,10)
ob.mul(2,4)
ob.div(8,2)

