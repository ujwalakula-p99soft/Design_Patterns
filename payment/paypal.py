from .payment_strategy import PaymentStrategy


class PaypalPayment(PaymentStrategy):

    def pay(self,amount):

        return f"Paid ₹{amount} using PayPal"