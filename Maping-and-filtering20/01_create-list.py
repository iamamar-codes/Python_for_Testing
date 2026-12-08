l = []
for i in range(5):
    num = input(f"Enter item: ")
    l.append(num)

print(l)


l1 = []
num = 0
while num <=5:
    num = int(input("Enter item : "))
    l1.append(num)
    num += 1
print(l1)
num=0
while num <=5:
    print(l1[num])
    num=num+1