student={
    "name":"Nikhil",
    "age":20
}

try:
    print(student["marks"])
except KeyError as e:
    print("Key not found",e)
else:
    print("Student details found")

finally:
    print("prog finished")