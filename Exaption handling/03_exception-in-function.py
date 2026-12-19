def fun1():
    print("Enting fun1")
    try:
        fun2()
    except Exception as e:
        print("Error occured")
    print("Leaving fun1")

def fun2():
    print("Enter fun2")
    res=10/0
    print(res)
    print("Enter fun2")
print("pgm started")
fun1()
print("pgm ended")

