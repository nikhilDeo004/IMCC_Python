
import random
import threading
import time
from datetime import date, timedelta
from katta_pkg.bhaav import get_bhaav


# Q1-Q5 and Q8: Classes

class Baap:
    def __init__(self, name, gun):
        self.name = name
        self.gun = gun

    def sanga(self):
        print(f"Mi {self.name}, mi {self.gun} ahe")

    def display(self):
        print("Name:", self.name)
        print("Gun:", self.gun)


class Porga(Baap):
    def __init__(self, name, age, gun, khisa):
        super().__init__(name, gun)
        self.age = age
        self.__khisa = khisa

    def display(self):
        print("---Porachi Mahiti---")
        super().display()
        print("Age:", self.age)
        print("Khisa:", self.__khisa)
        print()

    def __del__(self):
        print(f"{self.name} katta sodun ghari gela")

    def set_khisa(self, khisa):
        if khisa < 0:
            raise ValueError("Khisa minus madhye nasto re, yedzava ahes ka?")
        self.__khisa = khisa

    def get_khisa(self):
        return self.__khisa

    def treat_muli(self, items):
        bill = 0
        for item in items:
            bill += get_bhaav(item)

        if bill > self.__khisa:
            raise ValueError("Khisa rikama, Muli nighun geli!")

        self.__khisa -= bill
        return bill

    # Q9: Propose method
    def propose(self, muli):
        demand = muli.hotness * 100

        if self.__khisa < demand:
            raise MuliNakarError(muli.name)
        else:
            print("Muli ne hoy mhatla!")

    # Q9: Class method
    @classmethod
    def from_string(cls, text):
        name, age, khisa = text.split("-")
        return cls(name, int(age), "Hushar", int(khisa))


class Tapri:
    def __init__(self, name, location):
        self.name = name
        self.location = location


class Katta:
    def __init__(self):
        self.porgas = []
        self.tapri = Tapri("Patil Plaza", "Dp Road")

    def join_katta(self, porga):
        self.porgas.append(porga)

    def show_all(self):
        for porga in self.porgas:
            porga.display()


# Q6: File Handling and Exception Handling

try:
    with open("mulis.txt", "r") as file:
        mulis = file.readlines()

        for muli in mulis:
            name, hotness = muli.strip().split(",")
            hotness = int(hotness)

            if hotness > 10:
                raise ValueError("10 peksha jast hot? Waat laagli!")

            print("Name:", name)
            print("Hotness:", hotness)

except FileNotFoundError:
    print("Muliche list gayab ahe!")

except ValueError as e:
    print(e)

finally:
    print("Katta band zala")


# Q7: Random and DateTime

mulis = ["Priya", "Sneha", "Pooja", "Neha"]
crush = random.choice(mulis)

print("Todays crush:", crush)

today = date.today()
next_date = today + timedelta(days=7)

print("Todays Date:", today)
print("Todays Day:", today.strftime("%A"))
print("After 7 Days:", next_date)
print("Day After 7 Days:", next_date.strftime("%A"))


# Q8: Inheritance

porga1 = Porga("Nikhil", 22, "Hushar", 500)
porga2 = Porga("Mohit", 21, "Chatur", 1000)

porga1.display()
porga2.display()

print("Khisa:", porga1.get_khisa())
porga1.set_khisa(1000)
print("Updated Khisa:", porga1.get_khisa())

porga1.sanga()


# Q4: Treat Muli

bill = porga1.treat_muli(["chai", "vadapav", "pizza"])
print("Total Bill:", bill)
print("Remaining Khisa:", porga1.get_khisa())


# Q5: Katta

katta = Katta()
katta.join_katta(porga1)
katta.join_katta(porga2)
katta.show_all()


# Q9: Custom Exception and Muli Class

class MuliNakarError(Exception):
    def __init__(self, muli_name):
        self.muli_name = muli_name

    def __str__(self):
        return f"{self.muli_name} ne nakar dila!"


class Muli:
    def __init__(self, name, hotness):
        self.name = name
        self.hotness = hotness


# Q9: Custom Exception Testing

p1 = Porga("Rahul", 20, "Hushar", 1500)
m1 = Muli("Priya", 8)

try:
    p1.propose(m1)
except MuliNakarError as e:
    print(e)


# Q9: Class Method Testing

p3 = Porga.from_string("Rahul-20-1500")
p3.display()


# Q10: Multithreading

def send_reply(name, seconds):
    time.sleep(seconds)
    print(f"{name} replied to the katta!")


t1 = threading.Thread(target=send_reply, args=("Rahul", 3))
t2 = threading.Thread(target=send_reply, args=("Amit", 1))
t3 = threading.Thread(target=send_reply, args=("Sagar", 2))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("Sagle reply aale, katta khush!")
