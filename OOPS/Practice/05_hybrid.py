class Person:
    def walk(self):
        print("Walking")

class Student(Person):
    def study(self):
        print("Studying")

class Worker(Person):
    def work(self):
        print("Working")

class Intern(Student, Worker):
    pass

i = Intern()
i.walk()
i.study()
i.work()