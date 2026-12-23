class upper:
    @staticmethod
    def up():
        cap=''
        for i in range (ord('A'),ord('Z')+1):
            cap=cap+chr(i)
        print(cap)

class Alphabet(upper):
    @staticmethod
    def low():
        small=''
        for i in range (ord('a'),ord('z')+1):
            small=small+chr(i)
        print(small)
class Digit:
    @staticmethod
    def num():
        d=''
        for i in range (0,10):
            d=d+str(i)
        print(d)

class character(Alphabet,Digit):
    sc='@#?.!'

c1=character()
c1.up()
c1.low()
c1.num()
print(c1.sc)