balance = 2000


def deposit(amount):
    global balance
    if amount > 0:
        balance += amount
        print("Deposited successfully")
        print("Avl Balance is:", balance)
    else:
        print("Invalid amount")


def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
        print("Withdrew successfully")
        print("Avl Balance is:", balance)
    else:
        print("Insufficient balance")


def check_balance():
    return balance


print("Avl Blanace:",check_balance())
