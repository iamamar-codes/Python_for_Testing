class Bank:
    def __init__(self, balance, acc_no):
        self.__balance = balance
        self.__acc_no = acc_no

    def debit(self, amount):
        if amount <= 0:
            print("Invalid Amount")
        elif self.__balance >= amount:
            self.__balance -= amount
            print(f"Rs.{amount} is Debited Successfully")
            print(f"Available Balance: {self.__balance}")
        else:
            print("Insufficient Balance")

    def credit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Rs.{amount} is Successfully Credited")
            print(f"Available Balance: {self.__balance}")
        else:
            print("Invalid Amount")

    def check_balance(self):
        print(f"Current Balance: {self.__balance}")


b1 = Bank(10000, 1234)

b1.check_balance()
b1.debit(500000)
b1.credit(20000)
b1.check_balance()