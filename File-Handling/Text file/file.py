#1
name= input("Enter a name")
with open("text-file.txt", "w") as ptr:
    ptr.write(name)

#2
with open("text-file.txt","a") as ptr:
    for i in range (5):
        name=input("Enter a name")
        ptr.write(name+"\n")

#3
with open("text-file.txt","r") as ptr:
    res=ptr.read(7)
    print(res)
    ptr.close()


# ---------------------------------------READ METHODS--------------------------------------------

# ptr=open("text-file.txt","r")
# res=ptr.read()
# print(res)
# ptr.close()

# ptr=open("text-file.txt","r")
# res=ptr.read(7)
# print(res)
# ptr.close()

# ptr=open("text-file.txt","r")
# res=ptr.readline()
# print(res)
# ptr.close()

# ptr=open("text-file.txt","r")
# res=ptr.readlines()
# print(res)
# ptr.close()