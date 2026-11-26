balance = 1000

def deposit_global(amount):
    global balance
    balance += amount

def deposit(current, amount):
    return current + amount

deposit_global(500)
print(balance)                    # 1500

balance = deposit(balance, 200)
print(balance)                    # 1700