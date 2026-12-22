num1=int(input("Enter first Number"))
num2=int(input("Enter Second Number"))

grt= lambda num1,num2: "Number 1 is Greater" if num1>num2 else "Number 2 is greater"
print(grt(num1,num2))


f = lambda x: x * 2
print(f("ab"))
print(f(3))

