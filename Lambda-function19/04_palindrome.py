str1= input("Enter a string1: ")
str2=input("Enter a string2: ")

pl = lambda str1,str2: "Palindrome" if str1.upper()==str2.upper() else "not palindrome"
print(pl(str1,str2))