import random
from datetime import date,timedelta

from katta_pkg.bhaav import get_bhaav
import threading ,time

class Baap:
    def __init__(self,name,gun):
        self.name=name
        self.gun=gun

    def sanga(self):
        print("Name : ",self.name)
        print("Gun : ",self.gun)

class Porga(Baap):
    def __init__(self,name,age,khisa,gun):
        super().__init__(name,gun)
        self.age=age
        self.__khisa=khisa

    def display(self):
        self.sanga()
        print(self.age)
        print(self.__khisa)

    def get_khisa(self):
        return self.__khisa

    def set_khisa(self,amount):
        if amount < 0:
            raise ValueError("Khisa minus madhye nasto zavnya ")
        else:
            self.__khisa=amount

    def treat_muli(self,items):
        bill=0
        for item in items:
            try:
                bill+=get_bhaav(item)
            except KeyError:
                raise ValueError("Item not available")

        if bill > self.get_khisa():
            raise ValueError("Khisa rikama, Muli nighun geli!")

        self.set_khisa(self.get_khisa() - bill)
        return bill

    def __del__(self):
        return print(self.name," SOdun gela")

    def read_mulis(self):
        mulis=[]

        try:
            with open("mulis.txt","r") as f:
                for muli in f:
                    name,hotness=muli.strip().split(",")
                    hotness=int(hotness)
                    if hotness>10:
                        raise ValueError("10 peksha jasta Hot")
                    mulis.append(name)

                    print("Name : ",name)
                    print("Hotness : ",hotness)
        except FileNotFoundError:
            print("No muli")
            return []
        except ValueError as e:
            print("Value error:",e)
            return []
        finally:
            print("Katta band zala")
        return mulis

class Tapri:
    def __init__(self,name,location):
        self.name=name
        self.location=location

    def show_tapri(self):
        print("Tapri : ",self.name)
        print("Location : ",self.location)

class Katta:
    def __init__(self,name,location):
        self.tapri=Tapri(name,location)
        self.porge=[]

    def join_katta(self,porga):
        self.porge.append(porga)

    def show_all(self):
        self.tapri.show_tapri()

        for porga in self.porge:
            porga.display()

p1=Porga("NIkhil",22,5000,"Chutya")
p2 = Porga("Mohit", 21, 1000,"Yedzava")
p1.display()

p1.set_khisa(6000)
print("Updated Khisa : ",p1.get_khisa())

bill=p1.treat_muli(["chai","vadapaav"])

print(bill)
print(p1.get_khisa())

k1=Katta("Chai Point","Pune")
k1.join_katta(p1)
k1.join_katta(p2)

k1.show_all()

print(" ")

muli_names=p1.read_mulis()
print("Muli List : ",muli_names)

muli_names=p1.read_mulis()
if muli_names:
    crush=random.choice(muli_names)
    today=date.today()
    next_date=today+timedelta(days=7)

    print("Your Crush:", crush)
    print("Today's Date:", today)
    print("After 7 Days:", next_date)
    print("Weekday:", next_date.strftime("%A"))

p1.sanga()
print(" ")

p1.display()

print(get_bhaav("pizza"))

def message(name):
    print(name,"sent message")
    time.sleep(2)
    print(name,"received reply")

t1=threading.Thread(target=message,args=("Rahul",))
t2=threading.Thread(target=message,args=("Nikhil",))

t1.start()
t2.start()

t1.join()
t2.join()

print("All replies received!")

del p1

