class A:
    def dis_A(self):
        print("Inside the class A")

class B(A):
    def dis_B(self):
        print("Inside the calss B")

ob=B()
ob.dis_A()
ob.dis_B()



class parent:
    def __init__(self):
        self.a=10
class child(parent):
        pass

ob=child()
print(ob.a)
# print(ob.b)


class Avenger:
    def fight(self):
        print("Avenger fights the enemy")

class IronMan(Avenger):
    def repulsor(self):
        print("Iron Man fires repulsor beam")

i = IronMan()
i.fight()
i.repulsor()