from traceback import print_tb

from Day5.Lab003 import student_details

Student={"name":"Amar",
         "Age": 24,
         "Addr": "Sagar"}

print(Student)
print(type(Student))

Student["usn"]=840
print(Student)

Student["age"] =26
print(Student)