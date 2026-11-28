balance=1000
def deposit(amount):
    global balance
    balance+=amount
def withdraw(amount):
    global balance
    balance-=amount

deposit(100)
print("Total Balance:", balance)

withdraw(200)
print("Remaining Balance:", balance)