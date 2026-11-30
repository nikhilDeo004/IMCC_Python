class Baap:
    def __init__(self,name):
        self.name=name

class Porga(Baap):
    def __init__(self,name,khisa):
        super().__init__(name)
        self.khisa=khisa

p1=Porga("Nikhil",500)
print(p1.name)
print(p1.khisa)