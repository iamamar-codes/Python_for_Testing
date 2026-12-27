class Stusent:
    def __init__(self,name,cls):
        self.name=name
        self.cls=cls
s1=Stusent("Amar",10)
print(s1.name)
print(s1.cls)
del s1.name
del s1.cls
print(s1.cls)
