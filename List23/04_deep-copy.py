L=[10,20,['amar','python'],30]
print(L)
L1=L.copy()
print(L)
print(L1)
L[2][1]= "Devops"
print(L) #Devops
print(L1) #Devops
L[0]=100
print(L)
print(L1)