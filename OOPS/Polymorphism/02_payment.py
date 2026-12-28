class Payment:
    def pay(self):
        print("Payment through upi, debit Card")
class Gpay(Payment):
    def pay(self):
        print("Payment through Upi")
class Phonepe(Payment):
        def pay(self):
            print("Payment Through Debit Card")

g1=Gpay()
p1=Payment()
g1.pay()
p1.pay()