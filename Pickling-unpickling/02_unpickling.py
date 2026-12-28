import pickle
class Employee:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def dis(self):
        print(self.name)
        print(self.age)

f=open("text-file.txt","rb")
e=pickle.load(f)
print("obj is retrive")
e.dis()
f.close()