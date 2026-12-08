from operator import contains
from random import choice

l=[]
i=0
while i<=4:
    num=int(input("Enter a number: "))
    l.append(num)
    i=i+1
    print("Do you want to continue")
    print("Press Y for Yes, B for No")
    choice=(input())
    if choice=='A':
        continue
    else:
        break
print(l)



# L1=[10,20,30]
# print(L1)
# print(type(L1))
#
# L2=[10,11,"AMAR"]
# print(L2)
# print(len(L2))
# print(type(L2))