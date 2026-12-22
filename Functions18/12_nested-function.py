def outer():
    print("outer")
    def inner():
        print("inner")
    inner()
outer()
# inner() GIVE ERROR (WRONG PLACE FOR CALLING FUNCTION)
