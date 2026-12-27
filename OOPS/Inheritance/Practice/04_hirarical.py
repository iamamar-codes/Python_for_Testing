class Shape:
    def color(self):
        print("Color is red")

class Circle(Shape):
    pass

class Square(Shape):
    pass

c = Circle()
c.color()

s = Square()
s.color()