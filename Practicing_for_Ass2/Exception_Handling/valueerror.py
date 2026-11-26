try:
    age=int(input("ENter your age : "))
    print("Your age is : ",age)

except ValueError as e:
    print("Invaid input : ",e)

else:
    print("Age entered successfully")

finally:
    print("Program finished")