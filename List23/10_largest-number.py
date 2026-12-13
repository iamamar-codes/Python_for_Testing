l=[]
i=0
while i<=4:
    num=int(input("Enter numer: "))
    l.append(num)
    i=i+1
print(l)
larg=0
for i in l:
    if i>larg:
        larg=i
print("Largest number in List:",larg)



# l=[4,9,2,7]
# lar=0
# for i in l:
#     if i>lar:
#         lar=i
# print(lar)
