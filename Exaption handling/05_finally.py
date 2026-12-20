def fun1():
    print("Enting fun1")
    try:
        fun2()
    except Exception as e:
        print("Error occured in fun1")
    print("Leaving fun1")

def fun2():
    print("Enter fun2")
    try:
        res=10/0
        print(res)
    except Exception as e:
        print("Error Occured in Fun2")
        raise e
    finally:print("Leaving fun2")
print("pgm started")
fun1()
print("pgm ended")