class A:
    def __init__(self):
        self.a=10
class B:
    pass
class C(A,B):
    pass
c1=C()
print(c1.a)


class A:
   pass
class B:
    def __init__(self):
        self.a = 100
class C(A,B):
    pass
c1=C()
print(c1.a)