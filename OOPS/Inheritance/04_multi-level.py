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


class Shape:
    def draw(self):
        print("Drawing a shape")

class Rectangle(Shape):
    def sides(self):
        print("Rectangle has 4 sides")

class Square(Rectangle):
    def equal(self):
        print("Square has all equal sides")

s = Square()
s.draw()
s.sides()
s.equal()