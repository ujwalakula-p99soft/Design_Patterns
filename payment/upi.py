from .payment_strategy import PaymentStrategy


class UPIPayment(PaymentStrategy):

    def pay(self,amount):

        return f"Paid ₹{amount} using UPI"