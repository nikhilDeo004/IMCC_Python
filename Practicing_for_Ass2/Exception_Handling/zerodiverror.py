try:
    a=100
    b=int(input("Enter Divisor : "))

    result=int(a/b)
    print("Result : ",result)

except ZeroDivisionError as e:
    print("Cannot divide with Zero ",e)

else:
    print("Divison Successfull")

finally:
    print("Program finished")