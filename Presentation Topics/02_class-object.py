class Student:
    def __init__(self,name):
        self.name=name
    def get_avg(self):
        l=[]
        i=1
        while i<=3:
            marks= int(input(f"Sub{i} Marks:"))
            l.append(marks)
            i=i+1
        res=sum(l)/len(l)
        print(f"Student {self.name}'s Average is: {res:.2f}") #Number of Digits after Decimal
name=input("Enter a name:")
s1=Student(name)
s1.get_avg()
