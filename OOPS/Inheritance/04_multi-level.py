class grandfather:
    def land(self):
        print("5 acres of lang")
class father(grandfather):
    def house(self):
        print("Duplex")
class child(father):
    def gold(self):
        print("10g of Gold")

c=child()
c.gold()
c.house()
c.land()

