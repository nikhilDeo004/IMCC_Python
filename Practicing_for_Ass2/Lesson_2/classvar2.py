class Student:
    college = "ABC College"


s1 = Student()
s2 = Student()

Student.college = "XYZ College"

print(s1.college)
print(s2.college)