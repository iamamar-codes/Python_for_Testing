class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def showNumbers(self):
        print(f"{self.real}i + {self.img}j")

    def __add__(self,c2):
        newReal= self.real + c2.real
        newImg= self.img + c2.img
        return Complex(newReal, newImg)

    def __sub__(self,c2):
        newReal= self.real - c2.real
        newImg= self.img - c2.img
        return Complex(newReal, newImg)

c1=Complex(1,5)
c1.showNumbers()
c2=Complex(3,2)
c2.showNumbers()

c3=c1+c2
c3.showNumbers()

c4=c1-c2
c4.showNumbers()