class Bank:

    def __init__(self):
        self.balance = 5000

    def get_balance(self):
        return self.balance


b1 = Bank()

print(b1.get_balance())