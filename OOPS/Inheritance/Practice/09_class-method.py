class Person:
    name="anonymus"
    phone=00000

    @classmethod
    def changeName(self,name,phone):
        self.name=name
        self.phone=phone

c1=Person()
c1.changeName("AMAR",12345)
print(c1.name)
print(c1.phone)
print(Person.name)
print(Person.phone)