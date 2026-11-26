name="Nik"
try:
    print(name)
except NameError as e:
    print("Variable not defined ",e)
else:
    print("Variable found successfully")

finally:
    print("Prog finished")