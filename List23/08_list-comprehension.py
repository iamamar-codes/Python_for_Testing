L=[1,2,3,4,5]
L1=[]
L1=[i for i in L if i%2==0]
print(L1)

#NORMAL WAY
L=[1,2,3,4,5]
L1=[]
for i in L:
    if i%2==0:
        L1.append(i)
    else:
        pass
print(L1)