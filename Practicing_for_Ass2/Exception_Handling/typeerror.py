
try:
    a = 10
    b = "20"

    result = a + b
    print("Result:", result)

except TypeError as e:
    print("Wrong data types!", e)

else:
    print("Addition successful.")

finally:
    print("Program finished.")
