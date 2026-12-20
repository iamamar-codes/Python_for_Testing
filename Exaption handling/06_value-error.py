try:
    a=int(input("Enter a number: "))
    b=int(input("Enter a number: "))
    res=a/b
    print(res)
except ValueError as e:
    print("It is VE")