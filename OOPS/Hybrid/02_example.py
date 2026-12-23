class A:
    def disp_A(self):
        print("Inside A")
class B(A):
    def disp_B(self):
        print("inside B")
class C(A):
    def disp_C(self):
        print("inside C")
class D(B):
    def disp_D(self):
        print("inside D")

class E(D):
    def disp_E(self):
        print("inside E")

c1=E()
c1.disp_E()
c1.disp_D()
c1.disp_B()
c1.disp_A()
c1=C()
c1.disp_C()
c1.disp_A()