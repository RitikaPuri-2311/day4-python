from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class GooglepayPayment(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using Googlepay")


class RazorpayPayment(Payment):

    def pay(self, amount):
        print(f"Paid {amount} using Razorpay")