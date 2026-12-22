class Even:
    divide= 2
    @classmethod
    def find(cls,num):
        res = num % Even.divide==0
        return res

print(Even.find(10))
print(Even.find(5))



