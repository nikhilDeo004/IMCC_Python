class Bank:

    def __init__(self):
        self.balance = 5000

    def get_balance(self):
        return self.balance

    def set_balance(self, amount):
        self.balance = amount


b1 = Bank()

print(b1.get_balance())

b1.set_balance(7000)

print(b1.get_balance())