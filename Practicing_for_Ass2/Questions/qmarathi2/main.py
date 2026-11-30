
import random
import threading
import time
from datetime import date, timedelta
from katta_pkg.bhaav import get_bhaav



class Baap:
    def __init__(self, name, gun):
        self.name = name
        self.gun = gun
    def sanga(self):
        print("Mi", self.name, "mi", self.gun, "ahe")


class Porga(Baap):
    def __init__(self, name, gun, age, khisa):
        super().__init__(name, gun)
        self.age = age
        self.__khisa = khisa

    # Q9: Class Method
    @classmethod
    def from_string(cls, data):
        name, gun, age, khisa = data.split("-")

        return cls(name, gun, int(age), int(khisa))

    def display(self):
        super().sanga()
        print("Age:", self.age)
        print("Khisa:", self.get_khisa())

    def __del__(self):
        print(self.name, "katta sodun ghari gela")

    def set_khisa(self, paise):
        if paise < 0:
            raise ValueError(
                "Khisa minus madhye nasto re, yedzava ahes ka?"
            )

        self.__khisa = paise

    def get_khisa(self):
        return self.__khisa

    def treat_muli(self, items):
        bill = 0

        for item in items:
            try:
                bill += get_bhaav(item)
            except KeyError:
                raise ValueError("Item not available!")

        if bill > self.get_khisa():
            raise ValueError("Khisa rikama, Muli nighun geli!")

        self.set_khisa(self.get_khisa() - bill)

        return bill

    # Q9: Propose method
    def propose(self, demand):

        if self.get_khisa() < demand:
            raise MuliNakarError("Muli ne nakar dila!")

        print(self.name, "got a yes!")


# -------------------------------
# Q5: Composition and Delegation
# -------------------------------

class Tapri:

    def __init__(self, name, location):
        self.name = name
        self.location = location

    def show_tapri(self):
        print("Tapri:", self.name)
        print("Location:", self.location)


class Katta:

    def __init__(self, name, location):
        self.porge = []
        self.tapri = Tapri(name, location)

    def join_katta(self, porga):
        self.porge.append(porga)

    def show_all(self):
        self.tapri.show_tapri()

        for porga in self.porge:
            porga.display()


# -------------------------------
# Q6: File Handling and Exceptions
# -------------------------------

def read_mulis():

    mulis = []

    try:
        with open("mulis.txt", "r") as f:

            for muli in f:
                name, hotness = muli.strip().split(",")

                hotness = int(hotness)

                if hotness > 10:
                    raise ValueError(
                        "10 peksha jast hot? Waat laagli!"
                    )

                mulis.append(name)

                print("Name:", name)
                print("Hotness:", hotness)

    except FileNotFoundError:
        print("Muliche list gayab ahe!")
        return []

    except ValueError as e:
        print("Invalid data:", e)
        return []

    finally:
        print("Katta band zala")

    return mulis


# -------------------------------
# Q7: Random and DateTime
# -------------------------------

muli_names = read_mulis()

if muli_names:

    crush = random.choice(muli_names)

    today = date.today()

    future_date = today + timedelta(days=7)

    print("\n--- Katta Future Planning ---")
    print("Your Crush:", crush)
    print("Today's Date:", today)
    print("After 7 Days:", future_date)
    print("Weekday:", future_date.strftime("%A"))


# -------------------------------
# Q9: Custom Exception
# -------------------------------

class MuliNakarError(Exception):
    pass


# -------------------------------
# Main Program: Q1 - Q8
# -------------------------------

p1 = Porga("Nikhil", "Hushar", 22, 500)
p2 = Porga("Mohit", "Chatur", 21, 1000)

print("\n--- Poranchi Mahiti ---")

p1.display()
p2.display()

p1.set_khisa(2000)

bill = p1.treat_muli(["chai", "pizza"])

print("Total Bill:", bill)
print("Remaining Khisa:", p1.get_khisa())


# -------------------------------
# Q5: Katta Members
# -------------------------------

k1 = Katta("Chai Point", "Pune")

k1.join_katta(p1)
k1.join_katta(p2)

k1.show_all()


# -------------------------------
# Q8: Inheritance
# -------------------------------

print("\n--- Baap ani Porga ---")

p1.display()


# -------------------------------
# Q9: Class Method and Custom Exception
# -------------------------------

print("\n--- Q9: Proposal ---")

p3 = Porga.from_string("Rahul-Hushar-20-500")

try:
    p3.propose(800)

except MuliNakarError as e:
    print(e)


# -------------------------------
# Q10: Multithreading
# -------------------------------

print("\n--- Q10: Message System ---")


def message(name):

    print(name, "sent message")

    time.sleep(2)

    print(name, "received reply")


t1 = threading.Thread(target=message, args=("Rahul",))
t2 = threading.Thread(target=message, args=("Amit",))
t3 = threading.Thread(target=message, args=("Sagar",))


t1.start()
t2.start()
t3.start()


t1.join()
t2.join()
t3.join()


print("All replies received!")


# -------------------------------
# End of Program
# -------------------------------

del p2
