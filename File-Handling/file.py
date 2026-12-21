name= input("Enter a name")
ptr=open("text-file.txt", "w")
ptr.write(name)
ptr.close()