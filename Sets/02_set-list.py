s1={10,20,40}
for i,j in enumerate(s1):
    print(i,j)


s2=set()
i=0
while i<=5:
    num=int(input("Enter a number"))
    s2.add(num)
    i=i+1
print(s2)

s2.update([60,70])
print(s2)

s2.discard(50)
print(s2)
