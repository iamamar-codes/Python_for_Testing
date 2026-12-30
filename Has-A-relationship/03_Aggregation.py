class Charger:
    def __init__(self,name):
        self.cname=name
    def getCharger(self):
        print("Get a new charger")

class Mobile:
    def __init__(self,name):
        self.mname=name
        self.c=""
    def hasMobile(self,P):
        self.c=P

m1=Mobile("Nokia")
c1=Charger("Ctype")

m1.hasMobile(c1)

print(m1.c.cname)
m1.c.getCharger()


del m1

print((c1.cname))
c1.getCharger()
