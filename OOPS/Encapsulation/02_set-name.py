class person:
    def __init__(self,name):
        self.__name=name
    def setter(self,n):
        self.__name=n
    def getter(self):
        return self.__name

p1=person("Amar")
r1=p1.getter()
print(r1)