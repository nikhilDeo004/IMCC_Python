class Book:
    def __init__(self, book_id, title, author, price):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.set_price(price)

    def display(self):
        print(" ")
        print("--Book Details--")
        print(self.book_id)
        print(self.title)
        print(self.author)
        print(self.get_price())
        print(" ")

    def set_price(self, value):
        if value < 0:
            raise ValueError("Price cannot be less than 0")
        self.__price=value

    def get_price(self):
        return self.__price

    def calculate_fine(self, days_late):
        if days_late <= 0:
            return 0
        elif days_late <= 7:
            return days_late * 5
        else:
            return (7 * 5) + (days_late - 7) * 10


class Library:
    def __init__(self):
        self.books=[]

    def add_books(self,book):
        self.books.append(book)
        print("Book added")

    def search_by_title(self, title):
        found = False
        for b in self.books:
            if title.lower() in b.title.lower():
                b.display()                  # delegation: Book displays itself
                found = True
        if not found:
            print("No book found with title:", title)


b1 = Book(1, "Python", "Eric", 500)
b2 = Book(2, "Java", "Patrik", 700)

b1.display()
b2.display()

b1.set_price(550)
print("Updated price:", b1.get_price())

try:
    b1.set_price(-1)
except ValueError as e:
    print("ValueError ",e)


print("Fine for 0 days :", b1.calculate_fine(0))
print("Fine for 5 days :", b1.calculate_fine(5))
print("Fine for 7 days :", b1.calculate_fine(7))
print("Fine for 10 days:", b1.calculate_fine(10))


lib=Library()
lib.add_books(b1)
lib.add_books(b2)

print("\nSearch results for 'python':")
lib.search_by_title("python")

print("\nSearch results for 'java':")
lib.search_by_title("java")


try:
    f = open("books.txt", "r")
    for line in f.readlines():
        bid, title, author, price = line.strip().split(",")
        b = Book(int(bid), title, author, float(price))
        print("Loaded:", b.title)
    f.close()
except FileNotFoundError:
    print("Error: file not found")
except ValueError:
    print("Error: bad price in file")
finally:
    print("Done reading.")