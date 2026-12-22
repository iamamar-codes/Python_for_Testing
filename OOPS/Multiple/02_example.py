class A:
    def disp_A(self):
        print("Inside Class A")
class B:
    def disp_B(self):
        print("Inside Class B")
class C(A,B):
    def disp_C(self):
        print("Inside Class C")

c1=C()
c1.disp_A()
c1.disp_B()
c1.disp_C()