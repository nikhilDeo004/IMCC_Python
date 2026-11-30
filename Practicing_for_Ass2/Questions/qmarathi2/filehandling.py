
try:
    with open("mulis.txt", "r") as f:
        for muli in f:
            name, hotness = muli.strip().split(",")

            hotness = int(hotness)

            print("Name:", name)
            print("Hotness:", hotness)

except FileNotFoundError:
    print("File not found")

except ValueError:
    print("Invalid data")

finally:
    print("Program closed")
    
