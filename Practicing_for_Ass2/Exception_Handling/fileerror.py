try:
    file=open("nameerror.py","r")
    print(file.read())
    file.close()

except FileNotFoundError as e:
    print("File does not exist !",e)

else:
    print("File opened successfully")

finally:
    print("Program finished")