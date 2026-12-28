import pickle
class Employee:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def dis(self):
        print(self.name)
        print(self.age)

e1=Employee("Amar",24)
f1=open("text-file.txt","wb")
pickle.dump(e1,f1)
f1.close()