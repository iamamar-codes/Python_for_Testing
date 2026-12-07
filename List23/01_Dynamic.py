L=[]
i=0
while True:
    num=int(input("Enter a value"))
    L.insert(i,num)
    i=i+1
    print("Do you want to continue")
    print("Press 1 for Yes and 2 for No")
    choice= int(input())
    if choice==1:
        continue
    else:
        break
print(L)