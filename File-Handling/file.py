# name= input("Enter a name")
# ptr=open("text-file.txt", "w")
# ptr.write(name)
# ptr.close()t5


# ptr=open("text-file.txt","a")
# for i in range (5):
#     name=input("Enter a name")
#     ptr.write(name+"\n")
# ptr.close()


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

ptr=open("text-file.txt","r")
res=ptr.readlines()
print(res)
ptr.close()