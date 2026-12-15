class A:
    def dis_A(self):
        print("Inside the class A")

class B(A):
    def dis_B(self):
        print("Inside the calss B")

ob=B()
ob.dis_A()
ob.dis_B()