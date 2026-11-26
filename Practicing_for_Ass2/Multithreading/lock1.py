import threading

balance = 1000

lock = threading.Lock()

def withdraw(amount):
    global balance

    lock.acquire()

    if balance >= amount:
        print("Withdrawal successful:", amount)
        balance = balance - amount
        print("Remaining balance:", balance)
    else:
        print("Insufficient balance:", amount)

    lock.release()


t1 = threading.Thread(target=withdraw, args=(700,))
t2 = threading.Thread(target=withdraw, args=(500,))

t1.start()
t2.start()