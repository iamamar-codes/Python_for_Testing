def main():
    str=input("Enter a String")
    return str
def outer (ptr):
    print("Insert outer")
    def inner():
        print("Enter inner")
        res=ptr()
        ans=res.upper()
        print(ans)
        print("Leaving inner")
    print("Leaving outer")
    return inner
ref=outer(main)
ref()
