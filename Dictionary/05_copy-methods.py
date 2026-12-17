import copy

customer={"Name":"Amar",
          "age": 60,
          "phone": {"mob":911,
                    "lend": 100}}

print(customer)
c1=customer
c2=customer.copy()
c3=copy.deepcopy(customer)
customer["age"] = 70
customer["phone"]["land"]=52182

print(c1)
print(c2)
print(c3)