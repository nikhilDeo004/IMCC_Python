# # **Practical Coding Challenge 2: Bank ATM Withdrawal System 🏦**

# Topic: Multithreading + Lock

# ### **Scenario**

# You are developing an ATM system.

# A bank account has a total balance of **₹10,000**.

# Three customers try to withdraw money from the same account simultaneously.

# | Customer | Withdrawal amount |
# | -------- | ----------------- |
# | A        | ₹6,000            |
# | B        | ₹3,000            |
# | C        | ₹4,000            |

# ### **Your task**

# Write a Python program that:

# 1. Creates a shared variable `balance = 10000`.
# 2. Creates a Lock using `threading.Lock()`.
# 3. Creates a function `withdraw(amount)`.
# 4. Uses `global balance` inside the function.
# 5. Acquires the Lock before checking the balance.
# 6. If sufficient balance exists:
#    - Print withdrawal successful.
#    - Deduct the withdrawal amount.
#    - Print remaining balance.
# 7. Otherwise:
#    - Print insufficient balance.
# 8. Releases the Lock.
# 9. Creates three threads for customers A, B and C.
# 10. Starts all three threads.

# ### **Expected behaviour**

# **Initial balance**

# # **₹10,000**

# **Possible execution:**

# - Customer A withdraws ₹6,000.
# - Customer B withdraws ₹3,000.
# - Customer C's withdrawal fails.

# **Final balance**

# # **₹1,000**

# *The order of execution can vary, but the final balance will never become negative.*

# **Your goal:** Write the complete code yourself. I'll check it, explain mistakes and give you a correctness percentage.


import threading

balance = 10000

lock = threading.Lock()

def withdraw(amount):
    global balance

    lock.acquire()

    if amount > balance:
        print("Insufficient balance.")
        print(balance, ": Current Balance")

    elif amount <= balance:
        print("Withdrawal successful.")
        balance -= amount
        print(balance, ": Current Balance")

    lock.release()

    print("Thank you for banking with us!")
    print(" ")

A = threading.Thread(target=withdraw, args=(6000,))
B = threading.Thread(target=withdraw, args=(3000,))
C = threading.Thread(target=withdraw, args=(110000,))

A.start()
B.start()
C.start()
