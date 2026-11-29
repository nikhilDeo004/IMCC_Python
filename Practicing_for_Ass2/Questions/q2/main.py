class Account:
    def __init__(self, acc_no, holder_name, balance):          # Q1
        self.acc_no = acc_no
        self.holder_name = holder_name
        self.set_balance(balance)                              # Q3
        print(f"Account {self.acc_no} created")

    def __del__(self):                                         # Q1
        print(f"Account {self.acc_no} closed")

    def display(self):                                         # Q2
        print(f"Acc No: {self.acc_no} | Name: {self.holder_name} | Balance: Rs.{self.get_balance()}")

    def get_balance(self):                                     # Q3
        return self.__balance

    def set_balance(self, value):                              # Q3
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = value

    @staticmethod                                              # Q4
    def is_valid_amount(amount):
        return amount > 0

    def deposit(self, amount):                                 # Q4
        if not Account.is_valid_amount(amount):
            raise ValueError("Amount must be positive")
        self.set_balance(self.get_balance() + amount)

    def withdraw(self, amount):                                # Q4
        if not Account.is_valid_amount(amount):
            raise ValueError("Amount must be positive")
        if amount > self.get_balance():
            raise ValueError("Insufficient balance")
        self.set_balance(self.get_balance() - amount)


class Address:                                                 # Q5
    def __init__(self, city, pincode):
        self.city = city
        self.pincode = pincode

    def show(self):
        print(f"Branch Address: {self.city} - {self.pincode}")


class Bank:                                                    # Q5
    def __init__(self, bank_name, city, pincode):
        self.bank_name = bank_name
        self.accounts = []
        self.address = Address(city, pincode)

    def add_account(self, account):
        self.accounts.append(account)
        print(f"Added account {account.acc_no}")

    def show_all(self):
        print(f"\n--- {self.bank_name} ---")
        self.address.show()
        for acc in self.accounts:
            acc.display()


def apply_transactions(acc, filename):                         # Q6 (new)
    try:
        f = open(filename, "r")
        for line in f.readlines():
            t_type, amount = line.strip().split(",")
            amount = int(amount)
            if t_type == "deposit":
                acc.deposit(amount)
            elif t_type == "withdraw":
                acc.withdraw(amount)
            else:
                raise ValueError("Unknown transaction type")
            print("Done:", t_type, amount)
        f.close()
    except FileNotFoundError:
        print("Error: file not found")
    except ValueError as e:
        print("Error:", e)
    finally:
        print("Final balance:", acc.get_balance())


# ---------- Q2 ----------
a1 = Account(101, "Rahul", 5000)
a2 = Account(102, "Priya", 8000)

a1.display()
a2.display()

del a1
print("a1 deleted")

# ---------- Q3 ----------
a2.set_balance(9500)
print("Updated balance:", a2.get_balance())

try:
    a2.set_balance(-500)
except ValueError as e:
    print("Error:", e)

# ---------- Q4 ----------
a2.deposit(2000)
print("After deposit :", a2.get_balance())

a2.withdraw(1500)
print("After withdraw:", a2.get_balance())

try:
    a2.withdraw(50000)
except ValueError as e:
    print("Error:", e)

# ---------- Q5 ----------
bank = Bank("Pune Central Bank", "Pune", 411001)
bank.add_account(a2)
bank.show_all()

# ---------- Q6 (new) ----------
print("\n--- Q6: transactions from file ---")
a5 = Account(105, "Ravi", 5000)
apply_transactions(a5, "transactions.txt")

print("\n--- Q6: missing file ---")
apply_transactions(a5, "missing.txt")

print("End of program")