class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        sum=0
        for i in self.marks:
            sum=sum+i
        print(f"Student {self.name}'s Average is:",sum/3)

s1=Student("Amar",[90,97,95])
s1.get_avg()
s1.name="Amar Kushwaha"
s1.get_avg()