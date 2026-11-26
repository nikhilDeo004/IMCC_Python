# Practical Coding Challenge: Railway Ticket Booking System 🚆
# Topic: Python Multithreading + Lock
# Scenario
# You are developing a railway ticket booking system.

# A train has only 5 seats available.

# Three customers try to book tickets simultaneously:
# - Customer A wants 3 seats.
# - Customer B wants 2 seats.
# - Customer C wants 2 seats.
# All three customers are trying to book from the same train at nearly the same time.
# Your task
# Write a Python program that:
# 1. Creates a shared variable available_seats = 5.
# 2. Creates a function book_ticket(seats).
# 3. Creates a Lock using threading.Lock().
# 4. Uses acquire() before checking and modifying available seats.
# 5. If sufficient seats are available:
#    - Print booking successful.
#    - Deduct the booked seats.
#    - Print remaining seats.
# 6. Otherwise, print "Booking failed: Not enough seats".
# 7. Creates three threads for Customers A, B and C.
# 8. Starts all three threads.





import threading

available_seats = 5

booking_lock = threading.Lock()

def book_ticket(seats):
    global available_seats

    booking_lock.acquire()

    if seats <= available_seats:
        print("Booking successful")
        available_seats -= seats
        print("Remaining seats:", available_seats)

    else:
        print("Booking Failed. Not enough seats")
        print(available_seats, "seats are available")

    booking_lock.release()


booking1 = threading.Thread(target=book_ticket, args=(3,))
booking2 = threading.Thread(target=book_ticket, args=(2,))
booking3 = threading.Thread(target=book_ticket, args=(2,))

booking1.start()
booking2.start()
booking3.start()
