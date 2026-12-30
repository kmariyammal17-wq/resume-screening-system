class Paytm:
    def payment(self, amount):
        print("Payment through Paytm")
        print("Amount:", amount)

class GPay:
    def payment(self, amount):
        print("Payment through Google Pay")
        print("Amount:", amount)

class PhonePe:
    def payment(self, amount):
        print("Payment through PhonePe")
        print("Amount:", amount)

def make_payment(obj, amount):
    obj.payment(amount)

p1 = Paytm()
p2 = GPay()
p3 = PhonePe()

make_payment(p1, 1000)
make_payment(p2, 2000)
make_payment(p3, 3000)