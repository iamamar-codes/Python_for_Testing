import copy

L=[10,20,["Shweta","saloni"],30]
print(L)
L1=copy.deepcopy(L)
print(L)
print(L1)
L[2][0]='Simran'
print(L)
print(L1)