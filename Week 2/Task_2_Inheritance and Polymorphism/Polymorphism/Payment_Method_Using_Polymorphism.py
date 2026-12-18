class Payment:

    def pay(self):
        print("Processing payment")


class UPI(Payment):

    def pay(self):
        print("Payment completed using UPI")


class Card(Payment):

    def pay(self):
        print("Payment completed using Card")


class Cash(Payment):

    def pay(self):
        print("Payment completed using Cash")


payments = [UPI(), Card(), Cash()]

for payment in payments:
    payment.pay()