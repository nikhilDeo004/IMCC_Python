import threading
import time

def download1():
    print("Downloading File 1...")
    time.sleep(5)
    print("File 1 Downloaded")

def download2():
    print("Downloading File 2...")
    time.sleep(3)
    print("File 2 Downloaded")

def download3():
    print("Downloading File 3...")
    time.sleep(4)
    print("File 3 Downloaded")


t1 = threading.Thread(target=download1)
t2 = threading.Thread(target=download2)
t3 = threading.Thread(target=download3)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All downloads completed!")