l1=[]
i=0
while i<=4:
    num=int(input("Enter numer: "))
    l1.append(num)
    i=i+1
print(l1)
larg=0
for i in l1:
    if i>larg:
        larg=i
print("Largest number in List:",larg)



l2=[4,9,2,7]
lar=0
for i in l2:
    if i>lar:
        lar=i
print(lar)

print("--------Even Number----------------------")
l3 = [4, 9, 2, 7]
for i in l3:
    if i % 2 == 0:
        print(i)
