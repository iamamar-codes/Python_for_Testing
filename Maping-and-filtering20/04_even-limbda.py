l=[]
i=0
while i<=4:
    num=int(input("Enter a number"))
    l.append(num)
    i=i+1
print(l)

res=list(filter(lambda num:num%2==0,l))
print(res)
