
fruits = ["Apple", "Banana", "Mango"]

try:
    print(fruits[5])

except IndexError as e:
    print("Invalid list index!", e)

else:
    print("Fruit found successfully.")

finally:
    print("Program finished.")
