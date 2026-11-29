balance = 1000
def deposit(amount):
    global balance
    if amount>0:
        balance+=amount
        print("Deposited successfully")
        print("Avl Balance is:", balance)
    else:
        print("Invalid amount")
def withdraw(amount):
    global balance
    if amount<balance:
        balance -= amount
        print("Withdrew successfully")
        print("Avl Balance is:", balance)

    else:
        print("Insufficient balance")
def check_balance():
    global balance
    return balance
print("Avl Balance:",balance)
deposit(500)
withdraw(300)
deposit(-50)
withdraw(2000)
print(check_balance())