class father:
    def land(self):
        print("Father has a Land")
class mother:
    def jewellery(self):
        print("Mother has jewellery")
class child(father,mother):
    def bike(self):
        print("Child has bike")

c=child()
c.bike()
c.land()
c.jewellery()
