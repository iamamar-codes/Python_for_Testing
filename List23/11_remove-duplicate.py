l=[]
i=0
while i<=4:
    num=int(input("Enter your list elements: "))
    l.append(num)
    i=i+1
l1=[]
for i in l:
    if i in l1:
        pass
    else:
        l1.append(i)
print(l1)



# l=[1,2,3,3,2,5,6,75,4,7,3,4,51]
# l1=[]
# for i in l:
#     if i in l1:
#         pass
#     else:
#         l1.append(i)
# print(l1)