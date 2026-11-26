
fruits = ["Apple", "Banana", "Mango"]

student = {
    "name": "Rahul",
    "marks": 85
}

try:
    print("1. Division")
    print("2. List Index")
    print("3. Dictionary Key")
    print("4. Type Error")
    print("5. File Error")
    print("6. Raise Error")

    choice = int(input("Choose an option: "))

    if choice == 1:
        number = int(input("Enter a number: "))
        print(100 / number)

    elif choice == 2:
        index = int(input("Enter list index: "))
        print(fruits[index])

    elif choice == 3:
        key = input("Enter dictionary key: ")
        print(student[key])

    elif choice == 4:
        print(len(100))

    elif choice == 5:
        file = open("data.txt", "r")
        print(file.read())
        file.close()

    elif choice == 6:
        age = int(input("Enter age: "))

        if age < 0:
            raise ValueError("Age cannot be negative.")

        print("Valid age:", age)

    else:
        raise ValueError("Invalid menu option.")

except ValueError as e:
    print("Value Error:", e)

except ZeroDivisionError as e:
    print("Zero Division Error:", e)

except TypeError as e:
    print("Type Error:", e)

except IndexError as e:
    print("Index Error:", e)

except KeyError as e:
    print("Key Error:", e)

except FileNotFoundError as e:
    print("File Error:", e)

except Exception as e:
    print("Some other error occurred:", e)

else:
    print("Program executed successfully!")

finally:
    print("Thank you! Program finished.")
