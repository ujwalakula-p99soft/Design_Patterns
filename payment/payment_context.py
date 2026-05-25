from .payment_strategy import PaymentStrategy


class PaymentContext:

    def __init__(self, strategy:PaymentStrategy):

        self.strategy=strategy


    def set_strategy(self, strategy):

        self.strategy=strategy


    def execute_payment(self, amount):

        return self.strategy.pay(amount)