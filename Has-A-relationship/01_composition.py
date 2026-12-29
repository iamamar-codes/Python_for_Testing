class OS:
    def __init__(self):
        self.status=True
        print("os is ready")
        print("os is installing")
    def getOS(self):
        print("get good OS")

class Mobile:
    def __init__(self,name):
        self.mname=name
        self.o=OS()
        print("Mobile is ready")
        print("With Os installed")

m1=Mobile("Nokia")
print(m1.mname)
print(m1.o.status)
m1.o.getOS()

#-----------Composite prof------------------
del m1
print(m1.o.status)