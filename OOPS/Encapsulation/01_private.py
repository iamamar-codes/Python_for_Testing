class book:
    def __init__(self,page):
        self.__pages=page
    def setter(self,val):
        if val > 0:
            self.__pages=val
    def getter(self):
        return self.__pages
b1=book(100)
r1=b1.getter()
print(r1)
b1.setter(200)
r2=b1.getter()
print(r2)
b1.setter(-99) #Nothing happen
r3=b1.getter()
print(r3)