class Students:
    def __init__(self,name,age,usn):
        self.name=name
        self.age=age
        self.usn=usn
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Usn:",self.usn)

s1=Students("Amar", 23, 1234)
s1.display()
s2=Students("Hulk", 26, 1234)
s2.display()
s3=Students("Thor", 21, 7566)
s3.display()
s4=Students("Ironman", 22, 3554)
s4.display()
