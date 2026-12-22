class Calci:
    def __init__(self):
        self.brand="Casio"
        self.cost=1500
    def add(self, a, b):
        c= a+b
        return c
c1 = Calci()
print(c1.brand)
print(c1.cost)
res= c1.add(10,20)
print(res)