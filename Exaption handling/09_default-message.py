try:
    a=int(input("Enter a number: "))
    b=int(input("Enter a number: "))
    res=a/b
    print(res)
except Exception as e:
    print(e.__str__())